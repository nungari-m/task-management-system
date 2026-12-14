from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be empty.")
    return True


def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Description cannot be empty.")
    return True


def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Due date must be a real date in YYYY-MM-DD format.")
    return True