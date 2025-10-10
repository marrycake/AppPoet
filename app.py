from werkzeug.utils import safe_join
from flask import Flask, request, render_template, redirect, send_file, url_for
import os
import markdown
import hashlib

from LLM.deepseekAsyncGen import DeepseekAsyncGen
from apkReport import process_single_file_more_info
from memory import Memory
from persistence.mongoPersistence import MongoPersistence

# ---------------- 假设的 APK 处理函数 ----------------


llmGen = DeepseekAsyncGen(api_key="sk-9ede8c842c0a4588879be08bda35abde",
                          base_url="https://api.deepseek.com/v1")
memory = Memory("localhost", 6379, "123456")


# ---------------- Flask 配置 ----------------
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['REPORT_FOLDER'] = 'reports'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
app.config['MAX_CONTENT_LENGTH'] = 200 * 1024 * 1024  # 200MB

# ---------------- 首页 & 上传 ----------------


@app.route("/", methods=['GET'])
def index():
    return render_template("upload.html")

# ---------------- 上传分析接口 ----------------


@app.route("/upload", methods=['POST'])
async def upload_file():
    if 'apkfile' not in request.files:
        return "没有上传文件", 400
    file = request.files['apkfile']
    if file.filename == '':
        return "未选择文件", 400

    # 读取文件内容计算 SHA256
    file_bytes = file.read()
    file_hash = hashlib.sha256(file_bytes).hexdigest()

    # 保存 APK 文件
    save_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{file_hash}.apk")
    file.seek(0)
    file.save(save_path)

    # 调用 APK 处理函数，生成 Markdown
    md_content = await process_single_file_more_info(f"{file_hash}.apk",
                                                     app.config['UPLOAD_FOLDER'],
                                                     memory, llmGen)

    # 保存 Markdown 报告
    md_path = os.path.join(app.config['REPORT_FOLDER'], f"{file_hash}.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)

    return {"message": "分析完成", "file_hash": file_hash}, 200


# ---------------- 结果展示接口 ----------------
@app.route("/report/<file_hash>")
async def view_report(file_hash):
    md_path = os.path.join(app.config['REPORT_FOLDER'], f"{file_hash}.md")
    if not os.path.exists(md_path):
        return "报告不存在", 404

    with open(md_path, "r", encoding="utf-8") as f:
        md_content = f.read()

    html_content = markdown.markdown(
        md_content, extensions=['fenced_code', 'tables'])
    return render_template("result.html", html_content=html_content, file_hash=file_hash)


@app.route("/download/<file_hash>")
async def download_md(file_hash):
    # 构造文件路径
    md_filename = f"{file_hash}.md"
    md_path = safe_join(app.config['REPORT_FOLDER'], md_filename)

    # 检查文件是否存在
    if not os.path.exists(md_path):
        return "文件不存在", 404

    # 以附件形式下载，MIME 类型 text/markdown
    return send_file(md_path, as_attachment=True, download_name=md_filename, mimetype='text/markdown')


# ---------------- 运行 ----------------
if __name__ == '__main__':
    app.run(debug=True, port=5000)
