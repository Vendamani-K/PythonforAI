
import agent_runner


attempt_counter = 0


def fake_execute_tool(tool_name, arguments):

    global attempt_counter

    attempt_counter += 1

    print(f"Fake tool attempt: {attempt_counter}")

    # Fail the first two attempts
    if attempt_counter < 3:

        return {
            "success": False,
            "error": "Temporary tool failure"
        }

    # Succeed on the third attempt
    return {
        "success": True,
        "result": "Project found successfully"
    }


# Replace actual tool execution with our test function
agent_runner.execute_tool = fake_execute_tool


result = agent_runner.execute_with_retry(
    "search_project",
    {"project_name": "Agentic AI"}
)

print("\nFinal Result:")
print(result)

print("\nTesting maximum retry limit...")

attempt_counter = 0


def always_fail_tool(tool_name, arguments):

    global attempt_counter
    attempt_counter += 1

    return {
        "success": False,
        "error": "Tool unavailable"
    }


agent_runner.execute_tool = always_fail_tool

result = agent_runner.execute_with_retry(
    "search_project",
    {"project_name": "Agentic AI"}
)

print("\nFinal Failure Result:")
print(result)

print("Total Attempts:", attempt_counter)