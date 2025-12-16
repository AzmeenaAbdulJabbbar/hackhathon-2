"""
Custom exception classes for the CLI Todo Application.
"""


class ValidationError(Exception):
    """
    Base exception for all validation failures.
    Contains human-readable error message for CLI output.
    """
    pass


class TaskNotFoundError(Exception):
    """
    Raised when attempting to operate on a non-existent task ID.
    Includes the ID that was not found in the error message.
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} does not exist")


class InvalidTaskError(Exception):
    """
    Raised when task data fails validation (e.g., empty title).
    Includes specific validation failure in the error message.
    """
    pass