
evaluation_dataset = [

    # Category 1: Project search
    {
        "id": 1,
        "request": "Find the Agentic AI project.",
        "expected_tools": ["search_project"]
    },
    {
        "id": 2,
        "request": "Check the status of Agentic AI.",
        "expected_tools": ["search_project"]
    },
    {
        "id": 3,
        "request": "Search for the Agentic AI project.",
        "expected_tools": ["search_project"]
    },
    {
        "id": 4,
        "request": "Tell me about the Agentic AI project status.",
        "expected_tools": ["search_project"]
    },
    {
        "id": 5,
        "request": "Locate the Agentic AI project.",
        "expected_tools": ["search_project"]
    },

    # Category 2: Remaining days calculation
    {
        "id": 6,
        "request": "Calculate the remaining days for Agentic AI.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days"
        ]
    },
    {
        "id": 7,
        "request": "How many days are left for the Agentic AI project?",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days"
        ]
    },
    {
        "id": 8,
        "request": "Check how much time is left before the Agentic AI deadline.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days"
        ]
    },
    {
        "id": 9,
        "request": "Find the deadline and calculate the remaining days.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days"
        ]
    },
    {
        "id": 10,
        "request": "Calculate how many days remain until the Agentic AI deadline.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days"
        ]
    },

    # Category 3: Complete project report
    {
        "id": 11,
        "request": "Prepare a complete report for the Agentic AI project.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days",
            "prepare_project_report"
        ]
    },
    {
        "id": 12,
        "request": "Generate a full project report for Agentic AI.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days",
            "prepare_project_report"
        ]
    },
    {
        "id": 13,
        "request": "Create a detailed report about the Agentic AI project.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days",
            "prepare_project_report"
        ]
    },
    {
        "id": 14,
        "request": "Prepare the project status report including remaining days.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days",
            "prepare_project_report"
        ]
    },
    {
        "id": 15,
        "request": "I need a complete report with project status and deadline information.",
        "expected_tools": [
            "search_project",
            "calculate_remaining_days",
            "prepare_project_report"
        ]
    }
]
