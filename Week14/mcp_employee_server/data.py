
# data.py

# Sample project data for our MCP server.
# These are fictional records created for this assignment.

PROJECTS = [
    {
        "project_id": "PRJ-101",
        "project_name": "Employee Management System",
        "status": "In Progress",
        "start_date": "2026-01-01",
        "end_date": "2026-03-31",
        "employee_ids": ["EMP-001", "EMP-002"]
    },
    {
        "project_id": "PRJ-102",
        "project_name": "Inventory Management System",
        "status": "Completed",
        "start_date": "2026-02-01",
        "end_date": "2026-04-30",
        "employee_ids": ["EMP-002", "EMP-003"]
    },
    {
        "project_id": "PRJ-103",
        "project_name": "Customer Support Portal",
        "status": "Planning",
        "start_date": "2026-05-01",
        "end_date": "2026-07-31",
        "employee_ids": ["EMP-001", "EMP-003"]
    }
]

EMPLOYEES = [
    {
        "employee_id": "EMP-001",
        "name": "Arun Kumar",
        "department": "IT",
        "role": "Python Developer"
    },
    {
        "employee_id": "EMP-002",
        "name": "Priya Sharma",
        "department": "IT",
        "role": "Backend Developer"
    },
    {
        "employee_id": "EMP-003",
        "name": "Rahul Kumar",
        "department": "QA",
        "role": "Test Engineer"
    }
]
