
import ollama

from planner import AgentPlan


MODEL_NAME = "llama3.2:3b"


def generate_plan(user_request: str) -> AgentPlan:

    prompt = f"""
    You are an intelligent project management planning assistant.

    Create the smallest possible plan that completes
    the user's request.

    AVAILABLE TOOLS:

    1. search_project
    Arguments:
    - project_name

    2. calculate_remaining_days
    Arguments:
    - deadline

    3. prepare_project_report
    Arguments:
    - project_name
    - status
    - deadline
    - remaining_days

    IMPORTANT PLANNING RULES:

    RULE 1:
    If the user only asks to find a project
    or check its status, use ONLY search_project.

    RULE 2:
    Do not generate a report unless the user
    explicitly asks to prepare or generate a report.

    RULE 3:
    If the user asks only to calculate remaining days,
    use search_project first if the project deadline
    needs to be retrieved. Then use calculate_remaining_days.

    RULE 4:
    If the user asks for a complete project report,
    use these tools in this exact order:
    1. search_project
    2. calculate_remaining_days
    3. prepare_project_report

    RULE 5:
    Do not invent project information.

    RULE 6:
    For tools that depend on previous results,
    use an empty arguments dictionary {{}}.
    The execution engine will provide their arguments.

    RULE 7:
    Use only the available tools.

    RULE 8:
    Always number steps sequentially starting from 1.

    RULE 9:
    NEVER generate an empty steps list when the user's
    request can be completed using available tools.

    RULE 10:
    For a complete project report, ALWAYS generate
    exactly these three steps:

    Step 1:
    tool_name = search_project
    arguments = {{"project_name": "Agentic AI"}}

    Step 2:
    tool_name = calculate_remaining_days
    arguments = {{}}

    Step 3:
    tool_name = prepare_project_report
    arguments = {{}}

    RULE 11:
    The goal must describe what the user wants to accomplish.
    Do not use the goal as a replacement for execution steps.

    EXAMPLE:
    For a complete project report, generate all three steps
    in the exact order specified in RULE 10.

    USER REQUEST:
    {user_request}
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format=AgentPlan.model_json_schema()
    )

    plan = AgentPlan.model_validate_json(
        response.message.content
    )

    if not plan.steps:
        raise ValueError(
            "AI generated an empty plan. "
            "Please try generating the plan again."
        )

    return plan
