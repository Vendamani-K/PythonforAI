
from tools import (
    search_project,
    calculate_remaining_days,
    prepare_project_report
)

from schemas import (
    SearchProjectInput,
    CalculateDaysInput,
    PrepareReportInput
)


TOOL_REGISTRY = {

    "search_project": {
        "description": "Search for project information using its name.",
        "function": search_project,
        "schema": SearchProjectInput
    },

    "calculate_remaining_days": {
        "description": "Calculate the days remaining until a deadline.",
        "function": calculate_remaining_days,
        "schema": CalculateDaysInput
    },

    "prepare_project_report": {
        "description": "Generate a report using project information.",
        "function": prepare_project_report,
        "schema": PrepareReportInput
    }

}

from pydantic import ValidationError


def execute_tool(tool_name: str, arguments: dict):

    # Check whether the tool exists
    if tool_name not in TOOL_REGISTRY:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}"
        }

    tool = TOOL_REGISTRY[tool_name]

    try:
        # Validate the arguments
        validated_arguments = tool["schema"].model_validate(
            arguments
        )

        # Execute the Python function
        result = tool["function"](
            **validated_arguments.model_dump()
        )

        return {
            "success": True,
            "tool": tool_name,
            "result": result
        }

    except ValidationError as error:
        return {
            "success": False,
            "error": "Invalid tool arguments",
            "details": error.errors()
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
