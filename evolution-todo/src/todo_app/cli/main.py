"""
CLI entry point for the Todo Application with JSON persistence.
"""
import argparse
import sys
import os
from src.todo_app.core.store import JSONTaskStore
from src.todo_app.cli.commands import (
    AddCommand, ListCommand, UpdateCommand,
    DeleteCommand, CompleteCommand, IncompleteCommand
)

# Path to store JSON tasks
TASKS_FILE = os.path.join(os.path.dirname(__file__), "tasks.json")


def main():
    parser = argparse.ArgumentParser(
        prog='todo',
        description='A simple CLI todo application with persistence',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todo add "Buy groceries" "Milk, bread, eggs"
  todo list
  todo complete 1
  todo update 1 "New title" "New description"
  todo delete 1
        """.strip()
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands', required=True)

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('description', nargs='?', default='', help='Task description (optional)')

    # List command
    subparsers.add_parser('list', help='List all tasks')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('id', help='Task ID')
    update_parser.add_argument('title', help='New task title')
    update_parser.add_argument('description', nargs='?', default='', help='New task description (optional)')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', help='Task ID')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark task as complete')
    complete_parser.add_argument('id', help='Task ID')

    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark task as incomplete')
    incomplete_parser.add_argument('id', help='Task ID')

    args = parser.parse_args()

    # Use JSON store for persistence
    store = JSONTaskStore(TASKS_FILE)

    try:
        if args.command == 'add':
            command = AddCommand(store)
            command.execute(args.title, args.description)
        elif args.command == 'list':
            command = ListCommand(store)
            command.execute()
        elif args.command == 'update':
            command = UpdateCommand(store)
            command.execute(args.id, args.title, args.description)
        elif args.command == 'delete':
            command = DeleteCommand(store)
            command.execute(args.id)
        elif args.command == 'complete':
            command = CompleteCommand(store)
            command.execute(args.id)
        elif args.command == 'incomplete':
            command = IncompleteCommand(store)
            command.execute(args.id)
    except SystemExit:
        raise
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
