
import ollama

from tools import (
    search_project,
    calculate_remaining_days,
    prepare_project_report
)

from tool_registry import execute_tool


MODEL_NAME = "llama3.2:3b"


# Functions available to the LLM
AVAILABLE_TOOLS = [
    search_project,
    calculate_remaining_days,
    prepare_project_report
]


# Tool name to execution mapping
TOOL_FUNCTIONS = {
    "search_project": search_project,
    "calculate_remaining_days": calculate_remaining_days,
    "prepare_project_report": prepare_project_report
}


def ask_agent(user_request: str):

    messages = [
    {
        "role": "system",
        "content": """
        You are a project management AI assistant.

        You have access to three tools:
        1. Search project information.
        2. Calculate remaining days.
        3. Prepare a project report.

        Use the available tools whenever they are
        needed to answer the user's request.

        Do not invent project information.
        Explain the tool results clearly.
        """
    },
    {
        "role": "user",
        "content": user_request
    }
]

    # Ask the LLM to decide whether a tool is needed
    response = ollama.chat(
        model=MODEL_NAME,
        messages=messages,
        tools=AVAILABLE_TOOLS
    )

    print("\nLLM RESPONSE:")
    print(response.message.content)

    print("\nTOOL CALLS:")

    if not response.message.tool_calls:
        print("The model did not request a tool.")
        return response.message.content

    # Preserve the assistant's tool-call message
    messages.append(response.message)

    # Process tool calls
    for tool_call in response.message.tool_calls:

        tool_name = tool_call.function.name
        arguments = tool_call.function.arguments

        print("Tool:", tool_name)
        print("Arguments:", arguments)

        # Check that the requested tool is allowed
        if tool_name not in TOOL_FUNCTIONS:
            result = {
                "success": False,
                "error": "Tool is not allowed"
            }
        else:
            # Validate and execute through our registry
            result = execute_tool(tool_name, arguments)

        print("Tool result:", result)

        # Send the tool result back to the LLM
        messages.append({
            "role": "tool",
            "tool_name": tool_name,
            "content": str(result)
        })

    # Ask the LLM to produce the final answer
    final_response = ollama.chat(
        model=MODEL_NAME,
        messages=messages,
        tools=AVAILABLE_TOOLS
    )

    print("\nFINAL ANSWER:")
    print(final_response.message.content)

    return final_response.message.content


if __name__ == "__main__":

    request = input("Enter your task: ")

    ask_agent(request)
