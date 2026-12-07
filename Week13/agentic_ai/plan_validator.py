
from planner import AgentPlan


ALLOWED_TOOLS = {
    "search_project",
    "calculate_remaining_days",
    "prepare_project_report"
}


def validate_plan(plan: AgentPlan) -> bool:

    if not plan.steps:
        raise ValueError("Plan cannot be empty")

    if len(plan.steps) > 3:
        raise ValueError("Plan exceeds the maximum of 3 steps")

    expected_step = 1

    for step in plan.steps:

        if step.step_number != expected_step:
            raise ValueError("Invalid step order")

        if step.tool_name not in ALLOWED_TOOLS:
            raise ValueError("Unauthorized tool")

        expected_step += 1

    if "prepare_project_report" in [
        step.tool_name for step in plan.steps
    ]:
        tool_names = [step.tool_name for step in plan.steps]

        if "search_project" not in tool_names:
            raise ValueError(
                "A report requires project search first"
            )

        if "calculate_remaining_days" not in tool_names:
            raise ValueError(
                "A report requires remaining days calculation"
            )

    return True
