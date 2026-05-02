# Agent Form Composer

Agent Form Composer 是一个面向申报、评审、项目复盘场景的 AI Agent 成果说明生成器。

它可以把零散的项目背景、痛点、Agent 工作流、量化收益和 Token 消耗整理成一段适合填写表单的成果描述，并自动检查内容是否覆盖评审常见关注点。

## 项目亮点

- 将项目材料拆解为“痛点、Agent 逻辑、成果、Token 消耗”四类要素
- 自动生成 100 字以上的中文成果说明
- 输出 Markdown 报告，便于提交、归档或二次修改
- 内置自检规则，检查是否包含量化指标、Agent 协作流程和额度消耗
- 提供示例 JSON 输入、CLI 命令、单元测试和 GitHub Actions

## 快速开始

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -e .
agent-form-composer examples/project.json --output report.md
```

也可以直接运行：

```bash
PYTHONPATH=src python -m agent_form_composer.cli examples/project.json --output report.md
```

## 输入示例

```json
{
  "project_name": "申报材料 Agent 表单生成器",
  "scenario": "项目申报成果说明填写",
  "pain_points": [
    "人工填写材料时容易漏掉核心痛点",
    "成果表述不够量化",
    "Token 消耗和 Agent 协作逻辑难以统一说明"
  ],
  "agent_flow": [
    "解析表单要求并识别评分维度",
    "拆解项目背景、痛点、功能和成果",
    "生成成果说明初稿",
    "检查量化指标、Token 消耗和表达完整性"
  ],
  "deliverables": [
    "Python CLI 工具",
    "结构化 JSON 输入模板",
    "Markdown 成果报告",
    "自动自检建议"
  ],
  "metrics": {
    "time_saved_percent": 65,
    "missing_info_risk_reduction_percent": 70,
    "review_round_reduction_percent": 40,
    "estimated_tokens": 8200
  }
}
```

## 输出内容

生成的 `report.md` 会包含：

1. 项目概览
2. 核心痛点
3. Agent 工作流
4. 量化收益
5. Token 消耗估算
6. 可直接粘贴到表单里的成果说明
7. 自动自检结果

## 适合填写的表单说明

本项目适合用于回答类似问题：

> 请描述你使用 Agent 或 AI 驱动构建的具体成果，包括项目核心痛点、核心逻辑、是否包含关键推理、多 Agent 协作、Token plan 额度或增益额度等。

## 测试

```bash
pytest
```

## License

MIT
