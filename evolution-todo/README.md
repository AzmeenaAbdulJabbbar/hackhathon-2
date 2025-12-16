# Evolution Todo CLI Application

A simple command-line todo application built with Python 3.13+ that stores tasks in memory only.

## Features

- Add tasks with title and description
- List all tasks with status indicators
- Update task details
- Mark tasks as complete/incomplete
- Delete tasks by ID
- CLI help and usage information

## Requirements

- Python 3.13+
- UV package manager

## Setup

1. Install dependencies using UV:
   ```bash
   uv sync
   ```

2. The application is ready to use!

## Usage

### Add a task
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main add "Task title" "Task description (optional)"
```

### List all tasks
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main list
```

### Update a task
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main update 1 "New title" "New description (optional)"
```

### Mark task as complete
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main complete 1
```

### Mark task as incomplete
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main incomplete 1
```

### Delete a task
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main delete 1
```

### Get help
```bash
cd evolution-todo && uv run python -m src.todo_app.cli.main --help
```

## Architecture

The application follows a clean architecture with separation of concerns:

- `src/todo_app/models/task.py` - Task data model
- `src/todo_app/core/store.py` - In-memory task store
- `src/todo_app/core/validator.py` - Input validation
- `src/todo_app/core/exceptions.py` - Custom exception classes
- `src/todo_app/cli/main.py` - CLI entry point and command routing
- `src/todo_app/cli/commands.py` - Individual command implementations
- `src/todo_app/utils/formatter.py` - Output formatting utilities

## Memory-Only Persistence

Tasks are stored in memory only and are lost when the application process exits. This keeps the implementation simple and focused on core functionality.

## Development

Run tests:
```bash
cd evolution-todo && uv run python tests/test_basic_functionality.py
```

## License

MIT