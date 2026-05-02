from agent_form_composer import ProjectInput, generate_form_answer, validate_project


def sample_project() -> ProjectInput:
    return ProjectInput(
        project_name="测试 Agent",
        scenario="成果说明填写",
        pain_points=["人工整理慢", "容易遗漏量化指标"],
        agent_flow=["解析要求", "生成初稿", "自动自检"],
        deliverables=["CLI 工具", "报告模板"],
        metrics={
            "time_saved_percent": 60,
            "estimated_tokens": 5000,
        },
    )


def test_generate_form_answer_contains_core_fields():
    answer = generate_form_answer(sample_project())
    assert "测试 Agent" in answer
    assert "Token" in answer
    assert "60%" in answer
    assert len(answer) > 100


def test_validate_project_passes_complete_input():
    suggestions = validate_project(sample_project())
    assert suggestions == ["自检通过：内容已覆盖痛点、Agent 流程、量化成果和 Token 消耗。"]


def test_from_dict_requires_fields():
    try:
        ProjectInput.from_dict({"project_name": "x"})
    except ValueError as exc:
        assert "Missing required fields" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
