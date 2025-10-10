import json


import json


def generate_markdown_from_summary_json_to_line_str(summary_json: dict) -> list:
    lines = []

    # ------------------- 应用信息 -------------------
    app_info = summary_json.get("app_info", {})
    lines.append(f"# 📱 应用信息")
    lines.append("| 字段 | 值 |")
    lines.append("| ---- | --- |")
    lines.append(f"| 包名 | {app_info.get('package_name', '')} |")
    lines.append(f"| 应用名 | {app_info.get('app_name', '')} |")
    lines.append(f"| 版本 | {app_info.get('version', '')} |")
    lines.append(f"| SHA256 | {app_info.get('sha256', '')} |")
    lines.append(f"| MD5 | {app_info.get('md5', '')} |")
    lines.append("")

    # ------------------- 函数分析 -------------------
    functions = summary_json.get("function_analysis", [])
    lines.append("## 🔧 函数分析")
    if functions:
        for idx, func in enumerate(functions, 1):
            risk_level = func.get('risk_level', '').upper()
            if risk_level == "HIGH":
                risk_display = "**高** ⚠️"
            elif risk_level == "MEDIUM":
                risk_display = "**中** ⚠"
            else:
                risk_display = "**低**"

            code_suggestions = func.get("code_analysis_suggestions", {})
            triggers = "；".join(code_suggestions.get("trigger_conditions", []))
            key_methods = ", ".join(code_suggestions.get("key_methods", []))
            sensitive_params = ", ".join(
                code_suggestions.get("sensitive_parameters", []))

            lines.append(f"### {idx}. 方法: `{func.get('method_or_url','')}`")
            lines.append(f"- 描述: {func.get('description','')}")
            lines.append(f"- 可疑点: {func.get('suspicious_point','')}")
            lines.append(f"- 风险等级: {risk_display}")
            lines.append(f"- 调用链: `{func.get('call_chain','')}`")
            lines.append(f"- 关键方法: {key_methods}")
            lines.append(f"- 敏感参数: {sensitive_params}")
            lines.append(f"- 触发条件: {triggers}")

            # ------------------- 源码展示 -------------------
            source = func.get("source", {})
            code_type = source.get("code_type", "text")
            code_content = source.get("source_code", "")

            if code_content:
                if code_type.lower() == "java":
                    lines.append("```java")
                    lines.append(code_content)
                    lines.append("```")
                elif code_type.lower() == "davik":
                    lines.append("```json")
                    lines.append(code_content)
                    lines.append("```")
                else:
                    lines.append("```")
                    lines.append(code_content)
                    lines.append("```")
            lines.append("")  # 分隔每个函数

    # ------------------- 域名分析 -------------------
    domains = summary_json.get("domain_analysis", [])
    lines.append("## 🌐 域名/URL 分析")
    if domains:
        lines.append("| 序号 | 域名/URL | 描述 | 可疑点 | 风险等级 | 触发条件 |")
        lines.append(
            "| ---- | -------- | ---- | ------ | -------- | -------- |")
        for idx, domain in enumerate(domains, 1):
            triggers = "；".join(domain.get('trigger_conditions', []))
            risk_level = domain.get('risk_level', '').upper()
            if risk_level == "HIGH":
                risk_display = "**高** ⚠️"
            elif risk_level == "MEDIUM":
                risk_display = "**中** ⚠"
            else:
                risk_display = "**低**"
            lines.append(
                f"| {idx} | `{domain.get('url','')}` | {domain.get('description','')} | {domain.get('suspicious_point','')} | {risk_display} | {triggers} |")
        lines.append("")

    # ------------------- 权限分析 -------------------
    permissions = summary_json.get("permission_analysis", [])
    lines.append("## 🔑 权限分析")
    if permissions:
        lines.append("| 序号 | 权限 | 描述 | 可疑点 | 风险等级 | 触发条件 |")
        lines.append("| ---- | ---- | ---- | ------ | -------- | -------- |")
        for idx, perm in enumerate(permissions, 1):
            triggers = "；".join(perm.get('trigger_conditions', []))
            risk_level = perm.get('risk_level', '').upper()
            if risk_level == "HIGH":
                risk_display = "**高** ⚠️"
            elif risk_level == "MEDIUM":
                risk_display = "**中** ⚠"
            else:
                risk_display = "**低**"
            lines.append(
                f"| {idx} | `{perm.get('permission_name','')}` | {perm.get('description','')} | {perm.get('suspicious_point','')} | {risk_display} | {triggers} |")
        lines.append("")

    # ------------------- 汇总分析 -------------------
    suggestions = summary_json.get("code_analysis_suggestions", {})
    lines.append("## 📝 汇总关键分析建议")
    lines.append(
        f"- **关键方法**: `{', '.join(suggestions.get('key_methods', []))}`")
    lines.append(
        f"- **敏感参数**: `{', '.join(suggestions.get('sensitive_parameters', []))}`")
    lines.append(f"- **关键域名**: `{', '.join(suggestions.get('key_urls', []))}`")
    lines.append(
        f"- **关键权限**: `{', '.join(suggestions.get('key_permissions', []))}`")
    lines.append(
        f"- **触发条件**: `{', '.join(suggestions.get('trigger_conditions', []))}`")
    lines.append("")

    # ------------------- 总体风险 -------------------
    overall = summary_json.get("overall_risk", {})
    lines.append("## ⚠️ 总体风险")
    risk_level = overall.get('risk_level', '').upper()
    if risk_level == "HIGH":
        risk_display = "**高** ⚠️"
    elif risk_level == "MEDIUM":
        risk_display = "**中** ⚠"
    else:
        risk_display = "**低**"
    lines.append(f"- **风险等级**: {risk_display}")
    lines.append(f"- **风险总结**: {overall.get('risk_summary','')}")
    lines.append("")

    return lines


def generate_markdown_from_summary_json(summary_json: dict, md_file_path: str):

    lines = generate_markdown_from_summary_json_to_line_str(summary_json)
    # 写入 Markdown 文件
    with open(md_file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def generate_markdown_from_summary_json_str(summary_json: dict) -> str:

    lines = generate_markdown_from_summary_json_to_line_str(summary_json)
    return "\n".join(lines)
