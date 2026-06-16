from datetime import datetime

from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = []


def add_task(title, description, due_date):
    title = validate_task_title(title)
    description = validate_task_description(description)
    due_date_obj = validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date_obj.isoformat(),
        "completed": False,
        "created_at": datetime.now().isoformat(),
    }
    tasks.append(task)
    return task


def mark_task_as_complete(index):
    if not isinstance(index, int):
        raise ValueError("Task index must be an integer.")
    if index < 0 or index >= len(tasks):
        raise IndexError("Task index is out of range.")

    tasks[index]["completed"] = True
    return tasks[index]


def view_pending_tasks():
    return [task for task in tasks if not task["completed"]]


def calculate_progress():
    if not tasks:
        return 0.0

    completed_count = sum(1 for task in tasks if task["completed"])
    return round((completed_count / len(tasks)) * 100, 2)
