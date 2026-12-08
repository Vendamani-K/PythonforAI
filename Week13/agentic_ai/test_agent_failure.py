
import agent_runner

from planner import AgentPlan, PlanStep


def test_agent_stops_after_maximum_retries(monkeypatch):

    plan = AgentPlan(
        goal="Find Agentic AI project",
        steps=[
            PlanStep(
                step_number=1,
                tool_name="search_project",
                description="Search for project",
                arguments={"project_name": "Agentic AI"}
            )
        ]
    )

    attempts = []
    saved_states = []

    # Simulate a tool that always fails
    def fake_execute_tool(tool_name, arguments):

        attempts.append(tool_name)

        return {
            "success": False,
            "error": "Simulated tool failure"
        }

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

    result = agent_runner.execute_plan(
        plan,
        task_id="failure_test"
    )

    # Verify three attempts occurred
    assert len(attempts) == 3

    # Verify execution failed
    assert result["success"] is False

    # Verify failure was saved
    assert saved_states[-1]["status"] == "failed"

    print("\nFAILURE HANDLING TEST PASSED!")
    print("Maximum retry attempts:", len(attempts))
    print("Agent stopped after repeated failures.")


