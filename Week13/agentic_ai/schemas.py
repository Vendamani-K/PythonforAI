
from pydantic import BaseModel, Field


class SearchProjectInput(BaseModel):
    project_name: str = Field(
        min_length=1,
        max_length=100,
        description="Name of the project to search for"
    )


class CalculateDaysInput(BaseModel):
    deadline: str = Field(
        pattern=r"^\d{4}-\d{2}-\d{2}$",
        description="Project deadline in YYYY-MM-DD format"
    )


class PrepareReportInput(BaseModel):
    project_name: str = Field(min_length=1)
    status: str = Field(min_length=1)
    deadline: str = Field(
        pattern=r"^\d{4}-\d{2}-\d{2}$"
    )
    remaining_days: int
