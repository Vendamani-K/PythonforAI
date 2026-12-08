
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
def test_project_search_does_not_modify_data():
    from data import PROJECTS

    original_count = len(PROJECTS)

    search_project("Employee")

    assert len(PROJECTS) == original_count
