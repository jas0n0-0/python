from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be a string.")

    title = title.strip()
    if len(title) == 0:
        raise ValueError("Task title cannot be empty.")
    if len(title) > 100:
        raise ValueError("Task title must be 100 characters or fewer.")

    return title


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Task description must be a string.")

    description = description.strip()
    if len(description) == 0:
        raise ValueError("Task description cannot be empty.")
    if len(description) > 300:
        raise ValueError("Task description must be 300 characters or fewer.")

    return description


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date must be provided as a string in YYYY-MM-DD format.")

    due_date = due_date.strip()
    if len(due_date) == 0:
        raise ValueError("Due date cannot be empty.")

    try:
        parsed_date = datetime.strptime(due_date, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")

    today = datetime.today().date()
    if parsed_date < today:
        raise ValueError("Due date cannot be in the past.")

    return parsed_date
