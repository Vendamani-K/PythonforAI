
from dynamic_planner import generate_plan
from evaluation_dataset import evaluation_dataset


successful_tests = 0
failed_tests = 0


print("=" * 55)
print("AGENTIC AI EVALUATION")
print("=" * 55)


for test in evaluation_dataset:

    print(f"\nTest Case: {test['id']}")
    print("Request:", test["request"])

    try:

        # Generate plan using Ollama
        plan = generate_plan(test["request"])

        # Extract actual tool names
        actual_tools = [
            step.tool_name for step in plan.steps
        ]

        expected_tools = test["expected_tools"]

        print("Expected Tools:", expected_tools)
        print("Actual Tools:", actual_tools)

        # Compare actual and expected tools
        if actual_tools == expected_tools:

            print("Result: PASS")
            successful_tests += 1

        else:

            print("Result: FAIL")
            failed_tests += 1

    except Exception as error:

        print("Result: FAIL")
        print("Error:", error)

        failed_tests += 1


# Calculate evaluation accuracy
total_tests = len(evaluation_dataset)

accuracy = (successful_tests / total_tests) * 100


print("\n" + "=" * 55)
print("FINAL EVALUATION RESULTS")
print("=" * 55)

print("Total Tests:", total_tests)
print("Successful Tests:", successful_tests)
print("Failed Tests:", failed_tests)

print(f"Evaluation Accuracy: {accuracy:.2f}%")

if successful_tests >= 12:

    print("ASSIGNMENT TARGET ACHIEVED!")

else:

    print("ASSIGNMENT TARGET NOT ACHIEVED.")
