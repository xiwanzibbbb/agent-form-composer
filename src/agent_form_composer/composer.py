from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ProjectInput:
    project_name: str
    scenario: str
    pain_points: list[str]
    agent_flow: list[str]
    deliverables: list[str]
    metrics: dict[str, int | float]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ProjectInput":
        required = [
            "project_name",
            "scenario",
            "pain_points",
            "agent_flow",
            "deliverables",
            "metrics",
        ]
        missing = [key for key in required if key not in data]
        if missing:
            raise ValueError(f"Missing required fields: {', '.join(missing)}")

        return cls(
            project_name=str(data["project_name"]),
            scenario=str(data["scenario"]),
            pain_points=list(data["pain_points"]),
            agent_flow=list(data["agent_flow"]),
            deliverables=list(data["deliverables"]),
            metrics=dict(data["metrics"]),
        )


def validate_project(project: ProjectInput) -> list[str]:
    """Return actionable validation suggestions for a project description."""
    suggestions: list[str] = []

    if len(project.pain_points) < 2:
        suggestions.append("建议至少填写 2 个核心痛点，让成果背景更清晰。")
    if len(project.agent_flow) < 3:
        suggestions.append("建议补充 Agent 的任务拆解、生成、校验等关键流程。")
    if len(project.deliverables) < 2:
        suggestions.append("建议补充代码、报告、模板、测试等可交付成果。")

    metric_keys = set(project.metrics)
    if "estimated_tokens" not in metric_keys:
        suggestions.append("建议填写 estimated_tokens，用于说明 Token/额度消耗。")
    if not any(key.endswith("percent") for key in metric_keys):
        suggestions.append("建议加入百分比类量化收益，例如 time_saved_percent。")

    if not suggestions:
        suggestions.append("自检通过：内容已覆盖痛点、Agent 流程、量化成果和 Token 消耗。")

    return suggestions


def _metric_text(metrics: dict[str, int | float]) -> str:
    readable = {
        "time_saved_percent": "材料整理与修改时间预计减少",
        "missing_info_risk_reduction_percent": "关键信息遗漏风险预计降低",
        "review_round_reduction_percent": "人工评审修改轮次预计减少",
        "estimated_tokens": "累计消耗 Token 约",
    }

    parts: list[str] = []
    for key, value in metrics.items():
        label = readable.get(key, key.replace("_", " "))
        if key == "estimated_tokens":
            parts.append(f"{label} {int(value)}")
        elif key.endswith("percent"):
            parts.append(f"{label} {value}%")
        else:
            parts.append(f"{label} {value}")
    return "，".join(parts)


def generate_form_answer(project: ProjectInput) -> str:
    """Generate a form-ready Chinese project achievement description."""
    pain_text = "、".join(project.pain_points)
    flow_text = "；".join(project.agent_flow)
    deliverable_text = "、".join(project.deliverables)
    metrics_text = _metric_text(project.metrics)
    token_count = int(project.metrics.get("estimated_tokens", 0))

    return (
        f"我构建了一个名为“{project.project_name}”的 AI Agent 项目，主要用于{project.scenario}，"
        f"解决了{pain_text}等问题。该项目的核心逻辑是将表单要求转化为可执行的 Agent 工作流：{flow_text}。"
        f"在实现上，项目产出了{deliverable_text}，能够把零散项目描述整理成结构化成果说明，并自动检查是否覆盖核心痛点、"
        f"Agent 协作逻辑、量化收益和 Token 消耗。实际效果方面，{metrics_text}。"
        f"本次流程的 Token 消耗约为 {token_count}，主要用于需求分析、内容生成、成果优化和自检评审，"
        f"帮助我更高效地完成可提交、可复盘、可上传 GitHub 的 AI Agent 项目成果。"
    )


def compose_report(project: ProjectInput) -> str:
    suggestions = validate_project(project)
    answer = generate_form_answer(project)

    return f"""# {project.project_name}

## 1. 项目概览

- 使用场景：{project.scenario}
- 项目定位：面向表单填写、项目复盘和成果申报的 AI Agent 说明生成工具

## 2. 核心痛点

{chr(10).join(f"- {item}" for item in project.pain_points)}

## 3. Agent 工作流

{chr(10).join(f"{index + 1}. {item}" for index, item in enumerate(project.agent_flow))}

## 4. 可交付成果

{chr(10).join(f"- {item}" for item in project.deliverables)}

## 5. 量化收益与 Token 消耗

{chr(10).join(f"- {key}: {value}" for key, value in project.metrics.items())}

## 6. 表单可粘贴版本

{answer}

## 7. 自动自检

{chr(10).join(f"- {item}" for item in suggestions)}
"""
