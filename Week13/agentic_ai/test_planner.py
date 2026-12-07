
from planner import create_project_report_plan


plan = create_project_report_plan("Agentic AI")

print("AGENT GOAL:")
print(plan.goal)

print("\nEXECUTION PLAN:")
for step in plan.steps:
    print(
        f"Step {step.step_number}: "
        f"{step.tool_name} - {step.description}"
    )


print("\nPLAN VALIDATION:")

validated_plan = type(plan).model_validate(
    plan.model_dump()
)

print("Plan is valid!")
print("Total steps:", len(validated_plan.steps))

assert len(validated_plan.steps) == 3
assert validated_plan.steps[0].tool_name == "search_project"
assert validated_plan.steps[1].tool_name == "calculate_remaining_days"
assert validated_plan.steps[2].tool_name == "prepare_project_report"

