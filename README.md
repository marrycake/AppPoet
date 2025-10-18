

# AppPoet

AppPoet 是一个面向 APK 文件分析、特征提取、报告生成的自动化平台，集成了机器学习（MLP）、大语言模型（LLM）、缓存与持久化存储等多种能力。

---

## 运行环境依赖

1. **Python >= 3.10**
2. **Redis**：用于缓存和特征存储
	- 默认连接：`localhost:6379`，密码 `123456`
3. **MongoDB**：用于持久化存储分析结果
	- 默认连接字符串：`mongodb://admin:secret@localhost:27017/?authSource=admin`
	- 数据库名：`AppPoet`
4. **Deepseek API Key**：用于调用 Deepseek LLM 服务
	- 需在 `app.py` 或相关配置中设置 `api_key` 和 `base_url`

---

## 配置说明

请根据实际环境修改以下配置：

- Redis 连接参数（host, port, password）
- MongoDB 连接字符串和数据库名
- Deepseek API Key 与 base_url

如需自定义，请在 `app.py` 中修改。

---

## 项目结构

- `app.py`：主启动文件，批量分析 APK 并生成报告
- `apkReport.py`：核心分析逻辑，特征提取、报告生成、持久化
- `memory.py`：Redis 封装，缓存与特征存储
- `LLM/deepseekAsyncGen.py`：Deepseek LLM 接口
- `persistence/mongoPersistence.py`：MongoDB 持久化接口
- `reportGen/markdownGen.py`：报告 Markdown 生成
- `utils/`、`sourceFind/`、`Modules/`：工具与扩展模块

---

## 启动流程

1. 启动 Redis 服务
2. 启动 MongoDB 服务
3. 配置 Deepseek API Key
4. 安装依赖包
	```zsh
	pip install -r requirements.txt
	```
5. APK 文件请放入 `analyze_apks/` 目录，报告输出至 `reports/`
6. 运行主程序：
	```zsh
	python app.py
	```


---

## 主要功能模块

- **APK 批量分析**：自动遍历指定目录下 APK 文件，提取特征、生成报告
- **特征提取与描述**：结合 LLM 生成特征摘要与描述
- **MLP 分类**：对 APK 进行机器学习分类
- **报告生成**：输出 Markdown 格式报告，支持持久化存储
- **缓存与持久化**：Redis 用于特征缓存，MongoDB 用于结果存储

---

## License

本项目为私有项目，仅限授权范围内使用，禁止公开传播。
