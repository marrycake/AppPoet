import base64
import json
from typing import Any, Dict, List, Optional
from gridfs import GridFS
from pymongo import MongoClient
from .persistence import Persistence
import uuid
from bson import ObjectId


def _encode_preserve_surrogates(s: str) -> str:
    """把含非法 surrogate 的字符串安全编码为 base64"""
    if not isinstance(s, str):
        return s
    try:
        s.encode("utf-8")
        return s  # 可以直接 UTF-8 的保留原样
    except UnicodeEncodeError:
        b = s.encode("utf-16", "surrogatepass")
        return "b64_utf16:" + base64.b64encode(b).decode("ascii")


def _decode_preserve_surrogates(s: Any) -> Any:
    """把存储时的 b64_utf16 字符串解回原始形式"""
    if isinstance(s, str) and s.startswith("b64_utf16:"):
        b = base64.b64decode(s.split(":", 1)[1])
        return b.decode("utf-16", "surrogatepass")
    return s


def _prepare_for_mongo(data: Any) -> Any:
    """递归编码所有字符串"""
    if isinstance(data, dict):
        return {k: _prepare_for_mongo(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [_prepare_for_mongo(v) for v in data]
    elif isinstance(data, tuple):
        return tuple(_prepare_for_mongo(v) for v in data)
    elif isinstance(data, str):
        return _encode_preserve_surrogates(data)
    else:
        return data


def _restore_from_mongo(data: Any) -> Any:
    """递归解码所有 b64_utf16:xxx 字符串"""
    if isinstance(data, dict):
        return {k: _restore_from_mongo(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [_restore_from_mongo(v) for v in data]
    elif isinstance(data, tuple):
        return tuple(_restore_from_mongo(v) for v in data)
    elif isinstance(data, str):
        return _decode_preserve_surrogates(data)
    else:
        return data


class MongoPersistence(Persistence):
    """
    MongoDB 持久化，仅使用单集合存储。
    每条数据都有唯一的 apkId。
    """

    def __init__(self, uri: str, database: str):
        self.client = MongoClient(uri)
        self.db = self.client[database]
        self.main_collection_name: Optional[str] = None  # 主集合
        self.fs = GridFS(self.db)  # 用 GridFS 存储大文件

    # ---------------------- 集合设置 ----------------------
    def set_target(self, target: str) -> None:
        """设置主集合名"""

        self.main_collection_name = target
        return target in self.db.list_collection_names()

    # ---------------------- 插入 ----------------------
    def insert(self, data: Dict[str, Any]) -> int:
        if not self.main_collection_name:
            raise ValueError("请先调用 set_target 设置主集合名")

        safe_data = _prepare_for_mongo(data)
        result = self.db[self.main_collection_name].insert_one(safe_data)
        return 1 if result.acknowledged else 0

    def insert_many(self, data_list: List[Dict[str, Any]]) -> int:
        if not self.main_collection_name:
            raise ValueError("请先调用 set_target 设置主集合名")

        docs = []
        for data in data_list:
            app_id = str(uuid.uuid4())
            main_doc = {"apkId": app_id}
            main_doc.update(data)
            docs.append(main_doc)

        result = self.db[self.main_collection_name].insert_many(docs)
        return len(result.inserted_ids)

    # ---------------------- 查询 ----------------------
    def query(self, filter: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        if not self.main_collection_name:
            raise ValueError("请先调用 set_target 设置主集合名")

        filter = filter or {}
        safe_filter = _prepare_for_mongo(filter)  # ⚡ 对查询条件进行编码
        raw_results = list(
            self.db[self.main_collection_name].find(safe_filter))
        return [_restore_from_mongo(doc) for doc in raw_results]

    # ---------------------- 更新 ----------------------
    def update(self, filter: Dict[str, Any], update_data: Dict[str, Any]) -> int:
        if not self.main_collection_name:
            raise ValueError("请先调用 set_target 设置主集合名")
        result = self.db[self.main_collection_name].update_many(
            filter, {"$set": update_data}
        )
        return result.modified_count

    # ---------------------- 删除 ----------------------
    def delete(self, filter: Dict[str, Any]) -> int:
        if not self.main_collection_name:
            raise ValueError("请先调用 set_target 设置主集合名")

        result = self.db[self.main_collection_name].delete_many(filter)
        return result.deleted_count

    # ---------------------- JSON 文件接口（MongoDB无需操作） ----------------------
    def save(self) -> None:
        """MongoDB 不需要保存"""
        pass

    def load(self) -> None:
        """MongoDB 不需要加载"""
        pass

    def store_large_object(
        self, obj: Any, filename: Optional[str] = None
    ) -> str:
        """
        将任意 JSON-可序列化对象存入 GridFS
        :param obj: Python 对象
        :param filename: 可选文件名
        :return: GridFS 文件 ID（字符串）
        """
        data_bytes = json.dumps(obj).encode("utf-8")
        file_id = self.fs.put(data_bytes, filename=filename)
        return str(file_id)

    def load_large_object(self, file_id: str) -> Any:
        """
        从 GridFS 读取大对象
        :param file_id: GridFS 文件 ID
        :return: Python 对象
        """
        file_id = ObjectId(file_id)
        grid_out = self.fs.get(file_id)
        data_bytes = grid_out.read()
        return json.loads(data_bytes.decode("utf-8"))
