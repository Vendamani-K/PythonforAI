
from planner import AgentPlan, PlanStep


def test_project_report_plan_validation():

    plan = AgentPlan(
        goal="Prepare Agentic AI project report",
        steps=[
            PlanStep(
                step_number=1,
                tool_name="search_project",
                description="Find project details",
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

    validated_plan = AgentPlan.model_validate(
        plan.model_dump()
    )

    assert len(validated_plan.steps) == 3
    assert validated_plan.steps[0].tool_name == "search_project"
    assert validated_plan.steps[1].tool_name == "calculate_remaining_days"
    assert validated_plan.steps[2].tool_name == "prepare_project_report"

    print("Plan is valid!")
