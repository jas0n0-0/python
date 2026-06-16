from datetime import datetime

from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = []


def add_task(title, description, due_date, task_list=None):
    task_list = tasks if task_list is None else task_list
    if task_list is not tasks and not isinstance(task_list, list):
        raise TypeError("Task list must be a list.")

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

    task_list.append(task)
    return task


def mark_task_as_complete(index, task_list=None):
    if task_list is None:
        task_list = tasks
    elif isinstance(index, list) and isinstance(task_list, int):
        task_list, index = index, task_list

    if not isinstance(task_list, list):
        raise TypeError("Task list must be a list.")
    if not isinstance(index, int):
        raise ValueError("Task index must be an integer.")
    if index < 0 or index >= len(task_list):
        raise IndexError("Task index is out of range.")

    task_list[index]["completed"] = True
    return task_list[index]


def view_pending_tasks(task_list=None):
    task_list = tasks if task_list is None else task_list
    if not isinstance(task_list, list):
        raise TypeError("Task list must be a list.")
    return [task for task in task_list if not task["completed"]]


def calculate_progress(task_list=None):
    task_list = tasks if task_list is None else task_list
    if not isinstance(task_list, list):
        raise TypeError("Task list must be a list.")
    if not task_list:
        return 0.0

    completed_count = sum(1 for task in task_list if task["completed"])
    return round((completed_count / len(task_list)) * 100, 2)
