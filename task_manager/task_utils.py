from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Each task is a dictionary stored in this list
tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as error:
        print(f"Error: {error}")
        return False

    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    })
    print("Task added successfully!")
    return True


def mark_task_as_complete(index, tasks=tasks):
    """index starts at 0"""
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
        return True
    print("Error: Invalid task number.")
    return False


def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]
    if not pending:
        print("No pending tasks.")
    for number, task in enumerate(tasks, start=1):
        if not task["completed"]:
            print(f"{number}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending


def calculate_progress(tasks=tasks):
    if not tasks:
        return 0
    completed = sum(1 for task in tasks if task["completed"])
    return completed / len(tasks) * 100