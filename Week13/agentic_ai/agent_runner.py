
from tool_registry import execute_tool
from plan_validator import validate_plan

from memory import get_task_state, update_task_state



MAX_ATTEMPTS = 3


def execute_with_retry(tool_name, arguments):

    for attempt in range(1, MAX_ATTEMPTS + 1):

        print(f"\nAttempt {attempt} of {MAX_ATTEMPTS}")

        try:

            result = execute_tool(
                tool_name,
                arguments
            )

            if result["success"]:
                print("Tool executed successfully!")
                return {**result, "attempts": attempt}

            print("Tool execution failed:", result)

        except Exception as error:

            print("Tool raised an exception:", error)

            result = {
                "success": False,
                "error": str(error)
            }

        if attempt < MAX_ATTEMPTS:
            print("Retrying tool execution...")

    print("Maximum retry attempts reached.")

    return {**result, "attempts": MAX_ATTEMPTS}


# Tools that require human approval
APPROVAL_REQUIRED_TOOLS = {
    "prepare_project_report"
}


def request_human_approval(tool_name, arguments):

    if tool_name not in APPROVAL_REQUIRED_TOOLS:

        print("No human approval required.")
        return True

    print("\nHUMAN APPROVAL REQUIRED")

    print("Tool:", tool_name)
    print("Arguments:", arguments)

    approval = input(
        "Do you approve this action? (yes/no): "
    ).strip().lower()

    if approval == "yes":

        print("Human approval granted.")
        return True

    print("Human approval denied.")
    return False



def execute_plan(plan, task_id="task_001"):

    # Validate before executing anything
    validate_plan(plan)

    # Load previously saved task information
    saved_task = get_task_state(task_id) or {}

    # Restore previous execution state
    state = saved_task.get("state", {})

    print("\nLoaded Previous State:", state)

    for step in plan.steps:

        print(f"\nExecuting Step {step.step_number}")
        print("Tool:", step.tool_name)

        # Build arguments using previous results
        if step.tool_name == "search_project":

            arguments = step.arguments

        elif step.tool_name == "calculate_remaining_days":

            arguments = {
                "deadline": state["project"]["deadline"]
            }

        elif step.tool_name == "prepare_project_report":

            project = state["project"]

            arguments = {
                "project_name": project["name"],
                "status": project["status"],
                "deadline": project["deadline"],
                "remaining_days": state["remaining_days"]
            }

        else:
            raise ValueError("Unsupported tool")

        # Check human approval before execution
        approved = request_human_approval(
            step.tool_name,
            arguments
        )

        if not approved:

            update_task_state(task_id, {
                "state": state,
                "status": "approval_denied",
                "failed_step": step.step_number
            })

            print("Execution stopped because approval was denied.")

            return {
                "success": False,
                "error": "Human approval denied",
                "state": state
            }


        # Execute only after approval
        result = execute_with_retry(
            step.tool_name,
            arguments
        )

        print("Result:", result)

        # Stop if a tool fails
        if not result["success"]:

            update_task_state(task_id, {
                "state": state,
                "status": "failed",
                "failed_step": step.step_number,
                "error": result
            })

            print("Execution stopped due to tool failure.")

            return {
                "success": False,
                "error": result,
                "state": state
            }

        # Save results for subsequent steps
        if step.tool_name == "search_project":
            state["project"] = result["result"]

        elif step.tool_name == "calculate_remaining_days":
            state["remaining_days"] = result["result"]

        elif step.tool_name == "prepare_project_report":
            state["report"] = result["result"]

        # Persist state after every successful tool
        update_task_state(task_id, {
            "state": state,
            "status": "in_progress",
            "completed_step": step.step_number
        })

        print("Task state saved successfully!")

    # Save final execution status
    update_task_state(task_id, {
        "state": state,
        "status": "completed",
        "completed_step": len(plan.steps)
    })

    return {
        "success": True,
        "state": state
    }
