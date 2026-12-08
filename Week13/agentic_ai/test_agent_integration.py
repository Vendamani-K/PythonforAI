
import agent_runner

from planner import AgentPlan, PlanStep


def test_complete_agent_execution(monkeypatch):

    # Create a sample three-step plan
    plan = AgentPlan(
        goal="Prepare Agentic AI project report",
        steps=[
            PlanStep(
                step_number=1,
                tool_name="search_project",
                description="Search for project details",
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
                description="Prepare project report",
                arguments={}
            )
        ]
    )

    # Store the calls made to the tools
    executed_tools = []

    # Mock tool execution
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

        if tool_name == "prepare_project_report":
            return {
                "success": True,
                "result": "Agentic AI Project Report"
            }

    # Mock approval, memory loading and memory saving
    saved_states = []

    monkeypatch.setattr(
        agent_runner,
        "execute_tool",
        fake_execute_tool
    )

    monkeypatch.setattr(
        agent_runner,
        "request_human_approval",
        lambda tool_name, arguments: True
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

    # Execute the complete plan
    result = agent_runner.execute_plan(
        plan,
        task_id="integration_test"
    )

    # Verify successful execution
    assert result["success"] is True

    # Verify the correct tool execution order
    assert executed_tools == [
        "search_project",
        "calculate_remaining_days",
        "prepare_project_report"
    ]

    # Verify final state
    assert result["state"]["project"]["name"] == "Agentic AI"
    assert result["state"]["remaining_days"] == 24
    assert result["state"]["report"] == "Agentic AI Project Report"

    # Verify completed status was saved
    assert saved_states[-1]["status"] == "completed"

    print("\nINTEGRATION TEST PASSED!")
    print("All three tools executed in the correct order.")
    print("Final task state was saved successfully.")
