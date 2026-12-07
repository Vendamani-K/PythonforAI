
from tool_registry import execute_tool


def test_search_project():
    result = execute_tool(
        "search_project",
        {"project_name": "Agentic AI"}
    )

    assert result["success"] is True


def test_unknown_tool():
    result = execute_tool(
        "unknown_tool",
        {}
    )

    assert result["success"] is False


def test_invalid_arguments():
    result = execute_tool(
        "search_project",
        {"project_name": ""}
    )

    assert result["success"] is False
    assert result["error"] == "Invalid tool arguments"


def test_invalid_date_format():
    result = execute_tool(
        "calculate_remaining_days",
        {"deadline": "31-12-2026"}
    )

    assert result["success"] is False
