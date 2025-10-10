import asyncio
import json
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
import torch
from GetApkData import GetApkData
from LLM.LLMAsyncGen import LLMAsyncGen
from LLM.deepseekAsyncGen import DeepseekAsyncGen
from classification.MLPClassification import MLPClassifier
from descriptioniGen import asyncDescriptGen, descriptGen
from logger import Logger
from memory import Memory
from persistence.mongoPersistence import MongoPersistence
from reportGen.markdownGen import generate_markdown_from_summary_json_str
from sourceFind.source_finder import find_source_code_by_name
from tokenizer import encode_views_summary
import torch
import pandas as pd
from persistence.persistence import Persistence
from utils.tagGenerate import hash_from_file
from utils.textProcessing import extract_code_block

NUM_WORKERS = 32  # 根据你的 CPU 核心数调整
# llmGen = OllamaGen("gpt-oss:latest", "http://localhost:11434")
llmGen = DeepseekAsyncGen(api_key="sk-9ede8c842c0a4588879be08bda35abde",
                          base_url="https://api.deepseek.com/v1")
memory = Memory("localhost", 6379, "123456")
persistence = MongoPersistence(
    "mongodb://admin:secret@localhost:27017/?authSource=admin", "AppPoet")


def release_gpu():
    torch.cuda.empty_cache()    # 清理未使用的显存缓存
    torch.cuda.synchronize()    # 等待所有 CUDA 任务完成
    # 如果用到显式变量，可以手动删除并调用 gc
    import gc
    gc.collect()


def data_process():
    train_df = pd.read_csv("./datasets/Derbin-20Dataset-20Hashes.csv")
    sha256 = train_df['sha256'].values
    family = train_df['family'].values

    return sha256, family


def process_single_file(i, file_name, family, folder, feature_folder, memory: Memory, llmGen: LLMAsyncGen):
    file_path = os.path.join(folder, file_name)
    features_output_path = os.path.join(
        feature_folder, file_name + "_features.json")

    if not GetApkData(file_path, features_output_path):
        return None

    if not os.path.exists(features_output_path):
        return None  # 文件不存在则跳过

    try:
        feature_views = descriptGen(features_output_path, memory, llmGen)
        Logger.debug(
            f"<feature_views>: {json.dumps(feature_views)}")
        summary_views = json.loads(
            llmGen.generate_summary(json.dumps(feature_views)))
        Logger.debug(
            f"<summary_views>: {json.dumps(summary_views)}")
        combine_tokens = encode_views_summary(feature_views, summary_views)
        return combine_tokens.numpy(), family

    except Exception as e:
        print(f"[!] Error processing {file_name}: {e}")
        return None


async def process_single_file_more_info(file_name, folder, memory: Memory, llmGen: LLMAsyncGen):
    file_path = os.path.join(folder, file_name)

    apk_hash = hash_from_file(file_path, algorithm="sha256")

    if not persistence.set_target(apk_hash):
        if not GetApkData(file_path, persistence):
            return None

    feature_views = await asyncDescriptGen(
        persistence, memory, llmGen)

    summary_views_json = json.loads(extract_code_block(await llmGen.generate_summary(json.dumps(feature_views))))

    enriched_json = await enrich_function_source(
        summary_views_json, persistence)

    return generate_markdown_from_summary_json_str(
        enriched_json)


async def enrich_function_source(summary_json: dict, persistence: Persistence):
    """
    遍历 function_analysis 中的每个方法，查找源码并添加到 JSON。
    将 code_type 和 source_code 打包成 source 对象。
    """
    apk_hash = summary_json.get("app_info", {}).get("sha256", "")
    functions = summary_json.get("function_analysis", [])
    for func in functions:
        method_full_name = func.get("method_or_url")
        if not method_full_name:
            continue
        code_type, source_code = await find_source_code_by_name(method_full_name, persistence, apk_hash)
        func["source"] = {
            "code_type": code_type,
            "source_code": source_code or ""
        }
    return summary_json


def main():
    memory = Memory("localhost", 6379, "123456")
    folder = "./datasets"
    feature_folder = "./features"
    sha256_list, familys = data_process()

    all_embeddings = []
    all_families = []

    with ThreadPoolExecutor(max_workers=NUM_WORKERS) as executor:
        futures = []
        for i in range(len(sha256_list)):
            file_name = sha256_list[i]
            family = familys[i]
            futures.append(executor.submit(
                process_single_file, i, file_name, family, folder, feature_folder, memory))

        for future in as_completed(futures):
            result = future.result()
            if result:
                emb, fam = result
                all_embeddings.append(emb)
                all_families.append(fam)

    torch.save(all_embeddings, "all_embeddings.pt")
    torch.save(all_families, "all_families.pt")


def diagnostic_test():
    folder = "./datasets"
    feature_folder = "./features"

    # 赌博篡改
    file_name = "c7751512ae179d57f8f151cf599eb36448e5c2e93c1b52a3faa0f16a210ec3cf.apk"
    process_single_file_more_info(
        file_name, folder, feature_folder, memory, llmGen)
