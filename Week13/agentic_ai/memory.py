
import json
from pathlib import Path


MEMORY_FILE = Path(__file__).parent / "task_memory.json"


def load_memory():

    if not MEMORY_FILE.exists():
        return {}

    with open(MEMORY_FILE, "r") as file:
        return json.load(file)


def save_memory(memory):

    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)


def update_task_state(task_id, task_state):

    memory = load_memory()

    memory[task_id] = task_state

    save_memory(memory)


def get_task_state(task_id):

    memory = load_memory()

    return memory.get(task_id)
