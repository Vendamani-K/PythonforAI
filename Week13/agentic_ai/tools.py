
# Sample project information
PROJECTS = {
    "agentic ai": {
        "name": "Agentic AI Assessment",
        "status": "In Progress",
        "deadline": "2026-12-31"
    },

    "python ai": {
        "name": "Python for AI",
        "status": "Completed",
        "deadline": "2026-12-15"
    },

    "python for ai": {
        "name": "Python for AI",
        "status": "Completed",
        "deadline": "2026-12-15"
    }
}


def search_project(project_name: str) -> dict:
    """
    Search for a project using its name.
    Returns project information.
    """

    key = project_name.lower().strip()

    if key not in PROJECTS:
        raise ValueError(f"Project '{project_name}' not found")

    return PROJECTS[key]


from datetime import date


def calculate_remaining_days(deadline: str) -> int:
    """
    Calculate the number of days remaining
    until a project deadline.

    Expected date format: YYYY-MM-DD
    """

    deadline_date = date.fromisoformat(deadline)

    today = date.today()

    remaining_days = (deadline_date - today).days

    return remaining_days


def prepare_project_report(
    project_name: str,
    status: str,
    deadline: str,
    remaining_days: int
) -> str:
    """
    Prepare a report using project information.
    """

    report = f"""
    PROJECT COMPLETION REPORT
    -------------------------

    Project Name: {project_name}
    Status: {status}
    Deadline: {deadline}
    Remaining Days: {remaining_days}

    Report generated successfully.
    """

    return report


