"""
Input validation framework for the CLI Todo Application.
"""
from typing import Union


def validate_task_title(title: str) -> Union[bool, str]:
    """
    Validate that a task title is not empty or only whitespace.

    Args:
        title: The title to validate

    Returns:
        True if valid, error message string if invalid
    """
    if not title or not title.strip():
        return "Task title cannot be empty or contain only whitespace"
    return True


def validate_task_id(task_id: str) -> Union[bool, str]:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id: The task ID string to validate

    Returns:
        True if valid, error message string if invalid
    """
    try:
        id_int = int(task_id)
        if id_int <= 0:
            return "Task ID must be a positive integer"
        return True
    except ValueError:
        return "Task ID must be a valid integer"