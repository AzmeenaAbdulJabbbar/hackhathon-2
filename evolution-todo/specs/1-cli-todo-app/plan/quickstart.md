# Quickstart Guide: CLI Todo Application

## Development Setup

### Prerequisites
- Python 3.13+
- UV package manager

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd evolution-todo

# Install dependencies with UV
uv sync
```

### Project Structure
```
evolution-todo/
├── src/
│   └── todo_app/
│       ├── __init__.py
│       ├── models/
│       │   └── task.py          # Task data model
│       ├── core/
│       │   ├── store.py         # In-memory task store
│       │   └── validator.py     # Input validation
│       ├── cli/
│       │   ├── main.py          # CLI entry point
│       │   └── commands.py      # Command implementations
│       └── utils/
│           └── formatter.py     # Output formatting
├── tests/
│   ├── test_models.py
│   ├── test_store.py
│   ├── test_commands.py
│   └── test_formatter.py
├── pyproject.toml               # Project configuration
└── README.md
```

## Running the Application

### Direct Execution
```bash
# Run the CLI application
python -m src.todo_app.cli.main [command] [args]

# Or make it executable (after implementation)
python -m todo_app [command] [args]
```

### Available Commands
```bash
# Add a task
todo add "Task title" ["optional description"]

# List all tasks
todo list

# Update a task
todo update 1 "New title" ["New description"]

# Mark task as complete
todo complete 1

# Mark task as incomplete
todo incomplete 1

# Delete a task
todo delete 1

# Show help
todo --help
todo -h
```

## Development Workflow

### Running Tests
```bash
# Run all tests
uv run pytest

# Run specific test file
uv run pytest tests/test_store.py

# Run tests with coverage
uv run pytest --cov=src/todo_app
```

### Code Formatting
```bash
# Format code with Black (if added to project)
uv run black src/

# Check code style
uv run flake8 src/
```

## Key Implementation Notes

### Architecture
- Models: Pure data structures with minimal logic
- Core: Business logic and data operations
- CLI: Command parsing and user interaction
- Utils: Helper functions and formatting

### Error Handling
- All user-facing errors should provide clear, actionable messages
- Use appropriate exit codes (0 for success, non-zero for errors)
- Validate input before performing operations

### Testing Strategy
- Write tests before implementation (TDD)
- Test all validation scenarios
- Test all edge cases from the specification
- Verify CLI command outputs