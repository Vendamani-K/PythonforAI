
# server.py

import json
import logging
import sys
from datetime import date

from pydantic import ValidationError
from mcp.server.mcpserver import MCPServer

from data import PROJECTS, EMPLOYEES
from validation import (
    ProjectSearchInput,
    ProjectDaysInput,
    EmployeeProjectsInput
)


# --------------------------------------------------
# 1. Configure logging
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stderr)]
)

logger = logging.getLogger("employee_mcp_server")


# --------------------------------------------------
# 2. Create MCP server
# --------------------------------------------------

mcp = MCPServer("Employee Project Management Server")


# --------------------------------------------------
# 3. MCP Resources
# --------------------------------------------------

@mcp.resource("project://all")
def get_all_projects() -> str:
    """Return all available project records."""

    logger.info("Resource accessed: project://all")

    return json.dumps(PROJECTS, indent=2)


@mcp.resource("employee://all")
def get_all_employees() -> str:
    """Return all available employee records."""

    logger.info("Resource accessed: employee://all")

    return json.dumps(EMPLOYEES, indent=2)


# --------------------------------------------------
# 4. MCP Tool 1: Search project
# --------------------------------------------------

@mcp.tool()
def search_project(project_name: str) -> dict:
    """Search for a project using its name."""

    logger.info("Tool called: search_project")

    try:
        validated = ProjectSearchInput(
            project_name=project_name
        )

        results = [
            project for project in PROJECTS
            if validated.project_name.lower()
            in project["project_name"].lower()
        ]

        return {
            "success": True,
            "count": len(results),
            "projects": results
        }

    except ValidationError:
        return {
            "success": False,
            "error": "Invalid project search input."
        }


# --------------------------------------------------
# 5. MCP Tool 2: Calculate project days
# --------------------------------------------------

@mcp.tool()
def calculate_project_days(
    start_date: str,
    end_date: str
) -> dict:
    """Calculate the number of days between two dates."""

    logger.info("Tool called: calculate_project_days")

    try:
        validated = ProjectDaysInput(
            start_date=start_date,
            end_date=end_date
        )

        total_days = (
            validated.end_date - validated.start_date
        ).days

        return {
            "success": True,
            "start_date": str(validated.start_date),
            "end_date": str(validated.end_date),
            "total_days": total_days
        }

    except ValidationError:
        return {
            "success": False,
            "error": "Invalid dates. Check the date format and date order."
        }


# --------------------------------------------------
# 6. MCP Tool 3: Find employee projects
# --------------------------------------------------

@mcp.tool()
def get_employee_projects(employee_id: str) -> dict:
    """Find all projects assigned to an employee."""

    logger.info("Tool called: get_employee_projects")

    try:
        validated = EmployeeProjectsInput(
            employee_id=employee_id
        )

        employee = next(
            (
                emp for emp in EMPLOYEES
                if emp["employee_id"] == validated.employee_id
            ),
            None
        )

        if employee is None:
            return {
                "success": False,
                "error": "Employee not found."
            }

        assigned_projects = [
            project for project in PROJECTS
            if validated.employee_id in project["employee_ids"]
        ]

        return {
            "success": True,
            "employee": employee,
            "project_count": len(assigned_projects),
            "projects": assigned_projects
        }

    except ValidationError:
        return {
            "success": False,
            "error": "Invalid employee ID format."
        }


# --------------------------------------------------
# 7. Start MCP server
# --------------------------------------------------

if __name__ == "__main__":
    logger.info("Starting Employee Project Management MCP Server")

    mcp.run(transport="stdio")
