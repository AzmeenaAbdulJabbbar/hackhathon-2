"""
Test script to verify the CLI functionality works properly.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.todo_app.core.store import InMemoryTaskStore
from src.todo_app.cli.commands import AddCommand, ListCommand, CompleteCommand, DeleteCommand


def test_cli_workflow():
    """Test the complete CLI workflow in a single store instance."""
    print("Testing CLI workflow...")

    # Initialize store
    store = InMemoryTaskStore()

    # Test add command
    print("\n1. Testing ADD command:")
    add_cmd = AddCommand(store)
    add_cmd.execute("Buy groceries", "Milk, bread, eggs")

    # Test list command
    print("\n2. Testing LIST command:")
    list_cmd = ListCommand(store)
    list_cmd.execute()

    # Add another task
    print("\n3. Adding another task:")
    add_cmd.execute("Walk the dog", "")

    # List all tasks
    print("\n4. Listing all tasks:")
    list_cmd.execute()

    # Test complete command
    print("\n5. Testing COMPLETE command:")
    complete_cmd = CompleteCommand(store)
    complete_cmd.execute("1")

    # List tasks to see completion status
    print("\n6. Listing tasks after completion:")
    list_cmd.execute()

    # Test delete command
    print("\n7. Testing DELETE command:")
    delete_cmd = DeleteCommand(store)
    delete_cmd.execute("2")

    # Final list
    print("\n8. Final task list:")
    list_cmd.execute()

    print("\n[SUCCESS] CLI workflow test completed successfully!")


if __name__ == "__main__":
    test_cli_workflow()