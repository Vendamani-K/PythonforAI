
from tool_registry import execute_tool


# Tool 1: Search project
project_result = execute_tool(
    "search_project",
    {"project_name": "Agentic AI"}
)

print("PROJECT SEARCH:")
print(project_result)


# Tool 2: Calculate remaining days
if project_result["success"]:

    project = project_result["result"]

    days_result = execute_tool(
        "calculate_remaining_days",
        {"deadline": project["deadline"]}
    )

    print("\nREMAINING DAYS:")
    print(days_result)


    # Tool 3: Prepare report
    if days_result["success"]:

        report_result = execute_tool(
            "prepare_project_report",
            {
                "project_name": project["name"],
                "status": project["status"],
                "deadline": project["deadline"],
                "remaining_days": days_result["result"]
            }
        )

        print("\nFINAL REPORT:")
        print(report_result)
