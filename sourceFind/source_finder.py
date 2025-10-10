# source_finder.py

import os
import re
import json
import asyncio
from typing import Tuple, Optional
from persistence.persistence import Persistence

from utils.textProcessing import parse_full_method_name


async def find_source_code_by_name(method_full_name: str, persistence: Persistence, apk_hash: str) -> Tuple[str, Optional[str]]:
    """
    根据方法全名查找源代码，优先查 Java 源码，其次查 Davik 源码。

    :param method_full_name: 方法全名
    :param persistence: Davik 数据查询对象
    :param apk_hash: APK 哈希值，用于定位源码目录
    :return: (source_type, source_content) source_type: "java" 或 "davik"
    """
    source = await find_from_java_source_async(method_full_name, os.path.join("apk_java_source", apk_hash))

    if re.match(r"^cannot found source", source):
        return "davik", find_from_davik_source(method_full_name, persistence)

    return "java", source


async def find_from_java_source_async(method_full_name: str, source_dir: str) -> str:
    """
    异步调用 Java 程序查找方法源码

    :param method_full_name: 方法全名
    :param source_dir: Java 源码目录
    :return: 源码字符串，如果未找到则返回 "cannot found source <method_full_name>"
    """
    try:
        proc = await asyncio.create_subprocess_exec(
            "java", "-jar", "callgraph-1.0-SNAPSHOT.jar",
            os.path.join(source_dir, "sources"),
            method_full_name,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        stdout, stderr = await proc.communicate()
        stdout_content = stdout.decode().strip()
        stderr_content = stderr.decode().strip()

        if stdout_content:
            return stdout_content
        else:
            return f"cannot found source {method_full_name}"

    except Exception:
        return f"cannot found source {method_full_name}"


def find_from_davik_source(method_full_name: str, persistence: Persistence) -> Optional[str]:
    """
    从 Davik 数据库中查找方法源码

    :param method_full_name: 方法全名
    :param persistence: Davik 数据查询对象
    :return: 方法源码 JSON 字符串，未找到返回 None
    """
    class_part, method_name, params, return_type = parse_full_method_name(
        method_full_name)
    class_info = persistence.query(
        {"type": "class_info", "class_name": class_part})
    if not class_info:
        return None
    class_info = class_info[0]

    for method in class_info.get("methods", []):
        if method["name"] == method_name and method["input_params"] == params and method["return_type"] == return_type:
            return json.dumps({k: v for k, v in method.items() if k != "method_id"})
    return None
