import asyncio
import os
import hashlib

from LLM.deepseekAsyncGen import DeepseekAsyncGen
from apkReport import process_single_file_more_info
from memory import Memory
from persistence.mongoPersistence import MongoPersistence

# ---------------- 假设的 APK 处理函数 ----------------


llmGen = DeepseekAsyncGen(api_key="sk-9ede8c842c0a4588879be08bda35abde",
                          base_url="https://api.deepseek.com/v1")
memory = Memory("localhost", 6379, "123456")
persistence = MongoPersistence(
    "mongodb://admin:secret@localhost:27017/?authSource=admin", "AppPoet")

UPLOAD_FOLDER = 'uploads'
REPORT_FOLDER = 'reports'
ANALYZE_FOLDER = 'analyze_apks'


def caculate_file_hash(file_path: str) -> str:

    # 打开文件，读取内容，计算 SHA256
    with open(file_path, "rb") as f:
        file_data = f.read()  # 读取整个文件内容
        file_hash = hashlib.sha256(file_data).hexdigest()

    return file_hash


def apk_batch_analyze(folder: str):
    '''
    批量分析文件夹中的 APK 文件

    :param folder: 包含 APK 文件的文件夹路径
    '''
    for file_name in os.listdir(folder):
        if file_name.endswith(".apk"):
            file_path = os.path.join(folder, file_name)
            file_hash = caculate_file_hash(file_path)
            md_content = asyncio.run(process_single_file_more_info(
                file_name, folder, persistence, memory, llmGen))
            md_path = os.path.join(
                REPORT_FOLDER, f"{file_hash}.md")
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(md_content)


# ---------------- 运行 ----------------
if __name__ == '__main__':
    apk_batch_analyze(ANALYZE_FOLDER)
