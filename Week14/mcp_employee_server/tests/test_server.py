
import json

from server import get_all_projects, get_all_employees
# test_server.py

from server import (
    search_project,
    calculate_project_days,
    get_employee_projects
)


# Test 1: Successful project search
def test_search_project_success():
    result = search_project("Employee Management System")

    assert result["success"] is True
    assert result["count"] == 1


# Test 2: Invalid project search
def test_search_project_invalid():
    result = search_project("A")

    assert result["success"] is False


# Test 3: Successful date calculation
def test_calculate_project_days_success():
    result = calculate_project_days(
        "2026-01-01",
        "2026-03-31"
    )

    assert result["success"] is True
    assert result["total_days"] == 89


# Test 4: Invalid date range
def test_calculate_project_days_invalid():
    result = calculate_project_days(
        "2026-04-01",
        "2026-01-01"
    )

    assert result["success"] is False


# Test 5: Invalid date format
def test_calculate_project_days_invalid_format():
    result = calculate_project_days(
        "wrong-date",
        "2026-03-31"
    )

    assert result["success"] is False


# Test 6: Successful employee project lookup
def test_employee_projects_success():
    result = get_employee_projects("EMP-001")

    assert result["success"] is True
    assert result["project_count"] == 2


# Test 7: Invalid employee ID format
def test_employee_projects_invalid_format():
    result = get_employee_projects("EMP-ABC")

    assert result["success"] is False


# Test 8: Employee does not exist
def test_employee_projects_not_found():
    result = get_employee_projects("EMP-999")

    assert result["success"] is False
    assert result["error"] == "Employee not found."



# Test 9: Projects resource returns all projects
def test_projects_resource():
    result = json.loads(get_all_projects())

    assert len(result) == 3
    assert result[0]["project_id"] == "PRJ-101"


# Test 10: Employees resource returns all employees
def test_employees_resource():
    result = json.loads(get_all_employees())

    assert len(result) == 3
    assert result[0]["employee_id"] == "EMP-001"


# Test 11: Employee resource does not expose sensitive fields
def test_no_sensitive_employee_fields():
    result = json.loads(get_all_employees())

    for employee in result:
        assert "password" not in employee
        assert "salary" not in employee


# Test 12: Project data remains unchanged after searching
import copy
from data import PROJECTS

def test_project_search_does_not_modify_data():
    original_data = copy.deepcopy(PROJECTS)

    search_project("Employee")

    assert PROJECTS == original_data
