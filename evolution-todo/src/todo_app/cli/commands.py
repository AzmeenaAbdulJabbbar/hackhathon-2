"""
Individual command implementations for the CLI Todo Application.
"""
from typing import Optional
import sys
from ..core.store import InMemoryTaskStore
from ..core.validator import validate_task_title, validate_task_id
from ..core.exceptions import TaskNotFoundError, InvalidTaskError
from ..utils.formatter import format_task_list, format_single_task
from ..utils.sanitizer import validate_and_sanitize_task_title, validate_and_sanitize_task_description, validate_and_sanitize_task_id


class AddCommand:
    """Command to add a new task."""
    def __init__(self, store: InMemoryTaskStore):
        self.store = store

    def execute(self, title: str, description: str = None) -> None:
        """Execute the add command."""
        # Sanitize and validate title
        sanitized_title = validate_and_sanitize_task_title(title)

        # Sanitize and validate description
        sanitized_description = validate_and_sanitize_task_description(description)

        # Add the task
        task = self.store.add_task(sanitized_title, sanitized_description)
        print(f"Task added successfully")
        print(format_single_task(task))


class ListCommand:
    """Command to list all tasks."""
    def __init__(self, store: InMemoryTaskStore):
        self.store = store

    def execute(self) -> None:
        """Execute the list command."""
        tasks = self.store.list_tasks()
        print(format_task_list(tasks))


class UpdateCommand:
    """Command to update a task."""
    def __init__(self, store: InMemoryTaskStore):
        self.store = store

    def execute(self, task_id_str: str, title: str, description: str = None) -> None:
        """Execute the update command."""
        # Sanitize and validate task ID
        task_id = validate_and_sanitize_task_id(task_id_str)

        # Sanitize and validate title
        sanitized_title = validate_and_sanitize_task_title(title)

        # Sanitize and validate description
        sanitized_description = validate_and_sanitize_task_description(description)

        # Update the task
        task = self.store.update_task(task_id, sanitized_title, sanitized_description)
        if task is None:
            raise TaskNotFoundError(task_id)

        print(f"Task updated successfully")
        print(format_single_task(task))


class DeleteCommand:
    """Command to delete a task."""
    def __init__(self, store: InMemoryTaskStore):
        self.store = store

    def execute(self, task_id_str: str) -> None:
        """Execute the delete command."""
        # Sanitize and validate task ID
        task_id = validate_and_sanitize_task_id(task_id_str)

        # Delete the task
        success = self.store.delete_task(task_id)
        if not success:
            raise TaskNotFoundError(task_id)

        print(f"Task {task_id} deleted successfully")


class CompleteCommand:
    """Command to mark a task as complete."""
    def __init__(self, store: InMemoryTaskStore):
        self.store = store

    def execute(self, task_id_str: str) -> None:
        """Execute the complete command."""
        # Sanitize and validate task ID
        task_id = validate_and_sanitize_task_id(task_id_str)

        # Mark as complete
        success = self.store.complete_task(task_id)
        if not success:
            raise TaskNotFoundError(task_id)

        print(f"Task {task_id} marked as complete")


class IncompleteCommand:
    """Command to mark a task as incomplete."""
    def __init__(self, store: InMemoryTaskStore):
        self.store = store

    def execute(self, task_id_str: str) -> None:
        """Execute the incomplete command."""
        # Sanitize and validate task ID
        task_id = validate_and_sanitize_task_id(task_id_str)

        # Mark as incomplete
        success = self.store.incomplete_task(task_id)
        if not success:
            raise TaskNotFoundError(task_id)

        print(f"Task {task_id} marked as incomplete")