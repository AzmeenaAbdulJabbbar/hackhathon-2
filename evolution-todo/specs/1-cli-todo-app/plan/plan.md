# Implementation Plan: CLI Todo Application

**Feature**: CLI Todo Application
**Branch**: 1-cli-todo-app
**Created**: 2025-12-16
**Status**: Planned

## Technical Context

### Project Structure
- Language: Python 3.13+
- Dependency Manager: UV
- Source Location: `/src`
- CLI Framework: argparse (built-in Python module)
- Architecture: Modular design with separation of concerns

### Core Modules
1. `src/todo_app/models/task.py` - Task data model
2. `src/todo_app/core/store.py` - In-memory task store
3. `src/todo_app/core/validator.py` - Input validation
4. `src/todo_app/core/exceptions.py` - Custom exception classes
5. `src/todo_app/cli/main.py` - CLI entry point and command routing
6. `src/todo_app/cli/commands.py` - Individual command implementations
7. `src/todo_app/utils/formatter.py` - Output formatting utilities

### Dependencies
- Python 3.13+ standard library (argparse, dataclasses, typing)
- No external dependencies beyond Python standard library

## Constitution Check

### Adherence to Core Principles
- ✅ **Clean Code Architecture**: Modules will be separated by responsibility (models, core logic, CLI interface)
- ✅ **CLI-First Interface**: Application will use argparse for command-line interface with text I/O protocol
- ✅ **Type Safety and Documentation**: All functions will include type hints and docstrings
- ✅ **Memory-Only Persistence**: Tasks will be stored in memory using a simple class-based store
- ✅ **Test-First Development**: Tests will be written before implementation
- ✅ **Simple Data Structures**: Task model will use a dataclass with clear fields
- ✅ **AI Sub-Agents and Skills Support**: Implementation will support division of work among sub-agents

### Technology Stack Compliance
- ✅ **Python 3.13+**: Implementation will use modern Python features
- ✅ **UV Dependency Management**: Project will include pyproject.toml for UV
- ✅ **PEP 8 Standards**: Code will follow PEP 8 with Black formatting
- ✅ **Spec-Driven Workflow**: Implementation follows established workflow

## Research Summary

### Key Decisions
- **CLI Framework**: Using Python's built-in `argparse` module for command-line parsing
- **Data Storage**: In-memory list with integer IDs for tasks
- **Task Model**: Dataclass with id, title, description, and is_completed fields
- **Error Handling**: Custom exceptions with clear error messages

### Rationale
- `argparse` is part of the standard library and provides robust CLI functionality
- In-memory storage aligns with the memory-only persistence requirement
- Dataclass provides clean, simple data structure as required by constitution
- Custom exceptions allow for consistent error handling

## Phase 1: Data Model

### Task Data Model
```python
# src/todo_app/models/task.py
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    is_completed: bool = False
```

### Validation Rules Implementation
- Title validation: Non-empty after stripping whitespace
- ID validation: Positive integers only
- Error handling: Custom exceptions for validation failures

## Phase 2: Core Architecture

### In-Memory Store
```python
# src/todo_app/core/store.py
class InMemoryTaskStore:
    def __init__(self):
        self._tasks = {}  # id -> Task
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        # Implementation
        pass

    def get_task(self, task_id: int) -> Optional[Task]:
        # Implementation
        pass

    def list_tasks(self) -> List[Task]:
        # Implementation
        pass

    # Additional methods for update, delete, complete, incomplete
```

### CLI Command Structure
```python
# src/todo_app/cli/commands.py
class AddCommand:
    def execute(self, title: str, description: str = None) -> None:
        # Implementation
        pass

class ListCommand:
    def execute(self) -> None:
        # Implementation
        pass

# Similar classes for update, delete, complete, incomplete commands
```

## Mapping User Stories to Implementation

### User Story 1: Add Tasks (Priority: P1)
- **Function**: `InMemoryTaskStore.add_task(title, description)`
- **CLI Command**: `todo add "title" ["description"]`
- **Validation**: Title must not be empty/whitespace only
- **Sub-Agent Role**: Implementation agent handles core logic; Test agent creates validation tests

### User Story 2: List Tasks with Status (Priority: P1)
- **Function**: `InMemoryTaskStore.list_tasks()` and `formatter.format_tasks_list()`
- **CLI Command**: `todo list`
- **Display**: ID, title, description, status indicator
- **Sub-Agent Role**: Formatter agent handles display formatting; Test agent creates display tests

### User Story 3: Mark Tasks Complete/Incomplete (Priority: P2)
- **Functions**: `InMemoryTaskStore.complete_task(task_id)` and `InMemoryTaskStore.incomplete_task(task_id)`
- **CLI Commands**: `todo complete <id>` and `todo incomplete <id>`
- **Validation**: Task ID must exist
- **Sub-Agent Role**: Implementation agent handles state changes; Test agent creates state transition tests

### User Story 4: Update Task Details (Priority: P3)
- **Function**: `InMemoryTaskStore.update_task(task_id, title, description)`
- **CLI Command**: `todo update <id> "new_title" ["new_description"]`
- **Validation**: Task ID must exist, title must not be empty
- **Sub-Agent Role**: Implementation agent handles updates; Test agent creates update validation tests

### User Story 5: Delete Tasks by ID (Priority: P3)
- **Function**: `InMemoryTaskStore.delete_task(task_id)`
- **CLI Command**: `todo delete <id>`
- **Validation**: Task ID must exist
- **Sub-Agent Role**: Implementation agent handles deletion; Test agent creates deletion tests

### User Story 6: CLI Help and Usage (Priority: P2)
- **Function**: Built-in argparse help functionality
- **CLI Commands**: `todo --help`, `todo -h`, `todo` (with no args)
- **Sub-Agent Role**: CLI agent configures argparse; Documentation agent creates help text

## Sub-Agent and Skill Assignment

### Planning Sub-Agent
- Designs overall architecture and module structure
- Maps user stories to specific functions and classes
- Creates detailed implementation plan

### Implementation Sub-Agent
- Develops core functionality (store, models, CLI commands)
- Ensures type safety and documentation requirements
- Implements validation and error handling

### Test Sub-Agent
- Creates unit tests for all functions
- Implements tests for all acceptance scenarios
- Validates edge cases from specification

### CLI-UX Pattern Skill
- Ensures consistent command structure
- Formats help text and error messages consistently
- Applies CLI best practices

### Test-Writer Pattern Skill
- Generates comprehensive test cases
- Creates tests for validation rules and edge cases
- Ensures test coverage for all acceptance scenarios

### Validation Framework Skill
- Implements consistent input validation
- Handles validation errors with appropriate messages
- Applies validation rules across all operations

### Error Handling Pattern Skill
- Creates consistent error message formatting
- Implements appropriate exit codes
- Ensures all error paths are handled gracefully

## Implementation Checklist

### Phase 1: Setup and Data Model
- [ ] Create project structure: `src/todo_app/`
- [ ] Create `models/task.py` with Task dataclass
- [ ] Create `pyproject.toml` for UV dependency management
- [ ] Set up basic testing framework
- [ ] Write tests for Task model

### Phase 2: Core Storage Implementation
- [ ] Create `core/store.py` with InMemoryTaskStore class
- [ ] Implement add_task method with validation
- [ ] Implement get_task method
- [ ] Implement list_tasks method
- [ ] Implement update_task method
- [ ] Implement delete_task method
- [ ] Implement complete_task and incomplete_task methods
- [ ] Write comprehensive tests for store operations

### Phase 3: Validation and Error Handling
- [ ] Create `core/validator.py` with validation functions
- [ ] Implement title validation (non-empty after stripping)
- [ ] Implement ID validation (positive integers)
- [ ] Create custom exception classes
- [ ] Write tests for validation logic

### Phase 4: CLI Interface
- [ ] Create `cli/main.py` with argument parsing
- [ ] Create `cli/commands.py` with command classes
- [ ] Implement AddCommand
- [ ] Implement ListCommand
- [ ] Implement UpdateCommand
- [ ] Implement DeleteCommand
- [ ] Implement CompleteCommand
- [ ] Implement IncompleteCommand
- [ ] Configure argparse with proper help text
- [ ] Write integration tests for CLI commands

### Phase 5: Output Formatting
- [ ] Create `utils/formatter.py` with formatting functions
- [ ] Implement task list formatting
- [ ] Implement status indicators (✓ for complete, ○ for incomplete)
- [ ] Implement error message formatting
- [ ] Write tests for formatting utilities

### Phase 6: Integration and Testing
- [ ] Integrate all components
- [ ] Run full test suite
- [ ] Test all acceptance scenarios from spec
- [ ] Test all edge cases from spec
- [ ] Verify performance requirements (add/list under time limits)
- [ ] Test error handling paths

### Phase 7: Documentation and Final Checks
- [ ] Verify all functions have type hints
- [ ] Verify all public functions have docstrings
- [ ] Ensure code follows PEP 8/Black formatting
- [ ] Verify all constitution principles are followed
- [ ] Test with sample user workflows from specification
- [ ] Update README with setup and usage instructions