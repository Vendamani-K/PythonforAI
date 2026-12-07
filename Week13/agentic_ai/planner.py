
from pydantic import BaseModel, Field
from typing import Literal, Any


class PlanStep(BaseModel):

    step_number: int = Field(gt=0)

    tool_name: Literal[
        "search_project",
        "calculate_remaining_days",
        "prepare_project_report"
    ]

    description: str

    arguments: dict[str, Any] = Field(default_factory=dict)


class AgentPlan(BaseModel):

    goal: str

    steps: list[PlanStep]
