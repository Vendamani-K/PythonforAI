
# validation.py

from datetime import date
from pydantic import BaseModel, Field, field_validator


class ProjectSearchInput(BaseModel):
    project_name: str = Field(
        min_length=2,
        max_length=50
    )


class ProjectDaysInput(BaseModel):
    start_date: date
    end_date: date

    @field_validator("end_date")
    @classmethod
    def validate_end_date(cls, end_date, info):
        start_date = info.data.get("start_date")

        if start_date and end_date < start_date:
            raise ValueError("End date cannot be before start date")

        return end_date


class EmployeeProjectsInput(BaseModel):
    employee_id: str = Field(
        pattern=r"^EMP-\d{3}$"
    )
