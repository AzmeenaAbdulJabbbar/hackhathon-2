"""
Basic functionality tests for the CLI Todo Application.
"""
import sys
import os
# Add src directory to path so we can import the modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo_app.models.task import Task
from todo_app.core.store import InMemoryTaskStore
from todo_app.core.validator import validate_task_title, validate_task_id
from todo_app.utils.formatter import format_task_list, format_single_task


def test_task_model():
    """Test the Task data model."""
    task = Task(id=1, title="Test task", description="Test description", is_completed=False)
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.is_completed == False

    # Test with default values
    task2 = Task(id=2, title="Simple task")
    assert task2.id == 2
    assert task2.title == "Simple task"
    assert task2.description is None
    assert task2.is_completed == False

    print("[PASS] Task model tests passed")


def test_store_basic_operations():
    """Test basic store operations."""
    store = InMemoryTaskStore()

    # Test adding a task
    task = store.add_task("Test task", "Test description")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.is_completed == False

    # Test getting a task
    retrieved_task = store.get_task(1)
    assert retrieved_task is not None
    assert retrieved_task.id == 1
    assert retrieved_task.title == "Test task"

    # Test listing tasks
    tasks = store.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1

    print("[PASS] Store basic operations tests passed")


def test_store_update_operations():
    """Test store update operations."""
    store = InMemoryTaskStore()

    # Add a task first
    task = store.add_task("Original title", "Original description")
    original_id = task.id

    # Test updating the task
    updated_task = store.update_task(original_id, "New title", "New description")
    assert updated_task is not None
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"

    # Test partial update (only title)
    updated_task2 = store.update_task(original_id, title="Updated again")
    assert updated_task2 is not None
    assert updated_task2.title == "Updated again"
    assert updated_task2.description == "New description"  # Should remain unchanged

    print("[PASS] Store update operations tests passed")


def test_store_completion_operations():
    """Test store completion operations."""
    store = InMemoryTaskStore()

    # Add a task
    task = store.add_task("Test task")
    task_id = task.id

    # Verify it starts as incomplete
    assert task.is_completed == False

    # Mark as complete
    success = store.complete_task(task_id)
    assert success == True

    # Verify it's now complete
    completed_task = store.get_task(task_id)
    assert completed_task.is_completed == True

    # Mark as incomplete again
    success = store.incomplete_task(task_id)
    assert success == True

    # Verify it's now incomplete
    incomplete_task = store.get_task(task_id)
    assert incomplete_task.is_completed == False

    print("[PASS] Store completion operations tests passed")


def test_store_delete_operations():
    """Test store delete operations."""
    store = InMemoryTaskStore()

    # Add a task
    task = store.add_task("Test task to delete")
    task_id = task.id

    # Verify it exists
    assert store.get_task(task_id) is not None
    assert len(store.list_tasks()) == 1

    # Delete the task
    success = store.delete_task(task_id)
    assert success == True

    # Verify it's gone
    assert store.get_task(task_id) is None
    assert len(store.list_tasks()) == 0

    # Try to delete a non-existent task
    success = store.delete_task(999)
    assert success == False

    print("[PASS] Store delete operations tests passed")


def test_validator():
    """Test validation functions."""
    # Test valid title
    result = validate_task_title("Valid title")
    assert result is True

    # Test empty title
    result = validate_task_title("")
    assert result == "Task title cannot be empty or contain only whitespace"

    # Test whitespace-only title
    result = validate_task_title("   ")
    assert result == "Task title cannot be empty or contain only whitespace"

    # Test valid task ID
    result = validate_task_id("123")
    assert result is True

    # Test invalid task ID (non-numeric)
    result = validate_task_id("abc")
    assert result == "Task ID must be a valid integer"

    # Test invalid task ID (negative)
    result = validate_task_id("-5")
    assert result == "Task ID must be a positive integer"

    # Test invalid task ID (zero)
    result = validate_task_id("0")
    assert result == "Task ID must be a positive integer"

    print("[PASS] Validator tests passed")


def test_formatter():
    """Test formatting functions."""
    # Test single task formatting
    task = Task(id=1, title="Test Task", description="Test Description", is_completed=False)
    formatted = format_single_task(task)
    assert "ID: 1" in formatted
    assert "Title: Test Task" in formatted
    assert "Description: Test Description" in formatted
    assert "Status: TODO" in formatted  # Should show incomplete status

    # Test completed task formatting
    completed_task = Task(id=2, title="Completed Task", description=None, is_completed=True)
    formatted = format_single_task(completed_task)
    assert "Status: DONE" in formatted  # Should show complete status

    # Test task list formatting with empty list
    empty_list = format_task_list([])
    assert empty_list == "No tasks found"

    # Test task list formatting with tasks
    tasks = [
        Task(id=1, title="Task 1", description="Desc 1", is_completed=False),
        Task(id=2, title="Task 2", description="Desc 2", is_completed=True)
    ]
    formatted_list = format_task_list(tasks)
    assert "ID" in formatted_list
    assert "Status" in formatted_list
    assert "Title" in formatted_list
    assert "1" in formatted_list  # Task ID
    assert "2" in formatted_list  # Task ID
    assert "TODO" in formatted_list  # Incomplete status
    assert "DONE" in formatted_list  # Complete status

    print("[PASS] Formatter tests passed")


if __name__ == "__main__":
    test_task_model()
    test_store_basic_operations()
    test_store_update_operations()
    test_store_completion_operations()
    test_store_delete_operations()
    test_validator()
    test_formatter()

    print("\n[SUCCESS] All basic functionality tests passed!")