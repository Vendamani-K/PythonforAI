
from tools import (
    search_project,
    calculate_remaining_days,
    prepare_project_report
)


# Test Tool 1: Search project
project = search_project("Agentic AI")

print("PROJECT INFORMATION:")
print(project)


# Test Tool 2: Calculate remaining days
remaining_days = calculate_remaining_days(
    project["deadline"]
)

print("\nREMAINING DAYS:")
print(remaining_days)


# Test Tool 3: Prepare project report
report = prepare_project_report(
    project_name=project["name"],
    status=project["status"],
    deadline=project["deadline"],
    remaining_days=remaining_days
)

print("\nFINAL REPORT:")
print(report)
