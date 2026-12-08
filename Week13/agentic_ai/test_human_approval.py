
import agent_runner

from planner import AgentPlan, PlanStep


def test_agent_stops_when_approval_denied(monkeypatch):

    plan = AgentPlan(
        goal="Prepare Agentic AI project report",
        steps=[
            PlanStep(
                step_number=1,
                tool_name="search_project",
                description="Search project",
                arguments={"project_name": "Agentic AI"}
            ),
            PlanStep(
                step_number=2,
                tool_name="calculate_remaining_days",
                description="Calculate remaining days",
                arguments={}
            ),
            PlanStep(
                step_number=3,
                tool_name="prepare_project_report",
                description="Prepare report",
                arguments={}
            )
        ]
    )

    executed_tools = []
    saved_states = []

    def fake_execute_tool(tool_name, arguments):

        executed_tools.append(tool_name)

        if tool_name == "search_project":
            return {
                "success": True,
                "result": {
                    "name": "Agentic AI",
                    "status": "In Progress",
                    "deadline": "2026-12-31"
                }
            }

        if tool_name == "calculate_remaining_days":
            return {
                "success": True,
                "result": 24
            }

        return {
            "success": True,
            "result": "Project Report"
        }

    def fake_approval(tool_name, arguments):

        if tool_name == "prepare_project_report":
            return False

        return True

    monkeypatch.setattr(
        agent_runner,
        "execute_tool",
        fake_execute_tool
    )

    monkeypatch.setattr(
        agent_runner,
        "request_human_approval",
        fake_approval
    )

    monkeypatch.setattr(
        agent_runner,
        "get_task_state",
        lambda task_id: None
    )

    monkeypatch.setattr(
        agent_runner,
        "update_task_state",
        lambda task_id, state: saved_states.append(state.copy())
    )

    result = agent_runner.execute_plan(
        plan,
        task_id="approval_test"
    )

    assert result["success"] is False

    assert result["error"] == "Human approval denied"

    assert executed_tools == [
        "search_project",
        "calculate_remaining_days"
    ]

    assert saved_states[-1]["status"] == "approval_denied"

    print("\nHUMAN APPROVAL TEST PASSED!")
    print("Agent correctly stopped after approval was denied.")
