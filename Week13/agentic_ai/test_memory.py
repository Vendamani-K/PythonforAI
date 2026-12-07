
from memory import update_task_state, get_task_state


task = {
    "project_name": "Agentic AI",
    "status": "In Progress",
    "current_step": 2
}

# Save task information
update_task_state("task_001", task)

print("Task saved successfully!")

# Retrieve saved information
saved_task = get_task_state("task_001")

print("\nRetrieved Task:")
print(saved_task)
