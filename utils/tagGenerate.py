import hashlib
from pathlib import Path
from typing import Union


def hash_from_string(data: str, algorithm: str = "sha256") -> str:
    """
    根据字符串生成哈希值
    支持的算法: md5, sha1, sha256, sha512
    """
    h = hashlib.new(algorithm)
    h.update(data.encode("utf-8"))
    return h.hexdigest()


def hash_from_bytes(data: bytes, algorithm: str = "sha256") -> str:
    """
    根据字节数据生成哈希值
    支持的算法: md5, sha1, sha256, sha512
    """
    h = hashlib.new(algorithm)
    h.update(data)
    return h.hexdigest()


def hash_from_file(file_path: Union[str, Path], algorithm: str = "sha256", chunk_size: int = 8192) -> str:
    """
    根据文件生成哈希值 (支持大文件分块读取)
    支持的算法: md5, sha1, sha256, sha512
    """
    h = hashlib.new(algorithm)
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()
