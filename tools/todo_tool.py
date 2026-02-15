import json
import os

FILE = "data/todo.json"

def add_task(task):
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump([], f)

    with open(FILE, "r") as f:
        tasks = json.load(f)

    tasks.append(task.strip())

    with open(FILE, "w") as f:
        json.dump(tasks, f)

    print("✅ Task added!")


def list_tasks():
    if not os.path.exists(FILE):
        print("No tasks yet.")
        return

    with open(FILE, "r") as f:
        tasks = json.load(f)

    for i, task in enumerate(tasks):
        print(f"{i+1}. {task}")
