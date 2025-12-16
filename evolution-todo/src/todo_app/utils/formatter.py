"""
Output formatting utilities for the CLI Todo Application.
"""
from typing import List
from ..models.task import Task


def format_task_list(tasks: List[Task]) -> str:
    """
    Format a list of tasks for display in the CLI.

    Args:
        tasks: List of Task objects to format

    Returns:
        Formatted string representation of the tasks
    """
    if not tasks:
        return "No tasks found"

    # Create header
    header = f"{'ID':<4} | {'Status':<7} | {'Title':<20} | {'Description'}"
    separator = "-" * len(header)
    result = [header, separator]

    # Add each task
    for task in tasks:
        status = "DONE" if task.is_completed else "TODO"
        title = task.title[:18] + ".." if len(task.title) > 18 else task.title
        description = task.description or ""
        description = description[:30] + ".." if len(description) > 30 else description
        result.append(f"{task.id:<4} | {status:<7} | {title:<20} | {description}")

    return "\n".join(result)


def format_single_task(task: Task) -> str:
    """
    Format a single task for display in the CLI.

    Args:
        task: Task object to format

    Returns:
        Formatted string representation of the task
    """
    status = "DONE" if task.is_completed else "TODO"
    description = task.description or ""
    return f"ID: {task.id}\nTitle: {task.title}\nDescription: {description}\nStatus: {status}"