
from dynamic_planner import generate_plan
from agent_runner import execute_plan


def run_agent(user_request: str):

    print("\nUSER REQUEST:")
    print(user_request)

    # Generate a plan using the LLM
    plan = generate_plan(user_request)

    print("\nGENERATED PLAN:")
    print(plan.model_dump_json(indent=2))

    # Execute the generated plan
    result = execute_plan(plan)

    print("\nFINAL RESULT:")
    print(result)

    return result


if __name__ == "__main__":

    request = input("Enter your task: ")

    run_agent(request)
