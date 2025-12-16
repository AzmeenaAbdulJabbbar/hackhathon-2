# Data Model: CLI Todo Application

## Task Entity

### Attributes
- **id**: `int` (required, unique, positive)
  - Auto-generated sequential identifier
  - Primary key for task retrieval and operations
  - Remains constant even if other attributes change

- **title**: `str` (required, non-empty after stripping)
  - Descriptive name for the task
  - Must not be empty or contain only whitespace
  - Can contain special characters and Unicode

- **description**: `str | None` (optional)
  - Additional details about the task
  - Can be None or empty string
  - No validation beyond basic string type

- **is_completed**: `bool` (required, default: False)
  - Status indicator for task completion
  - False = incomplete, True = complete
  - Default value is False when task is created

### Relationships
- No relationships with other entities (standalone entity)

### State Transitions
- `is_completed` can transition from `False` to `True` (complete operation)
- `is_completed` can transition from `True` to `False` (incomplete operation)
- All other attributes remain stable across state transitions

## Task Store

### Structure
- **Storage**: Dictionary mapping `id: int` to `Task` objects
- **ID Generation**: Sequential starting from 1, incrementing with each new task
- **Access Pattern**: O(1) lookup by ID

### Operations
- **Create**: Add new Task with generated ID and initial state
- **Read**: Retrieve Task by ID
- **Update**: Modify Task attributes by ID
- **Delete**: Remove Task by ID
- **List**: Return all Tasks in the store

### Validation Rules
- **Title Validation**: Must not be empty or contain only whitespace after stripping
- **ID Validation**: Must be positive integer, must exist in store for operations
- **Description Validation**: No specific validation beyond type checking
- **Status Validation**: Only boolean values allowed for is_completed

## Error Types

### TaskNotFoundError
- Raised when attempting to operate on a non-existent task ID
- Includes the ID that was not found in the error message

### InvalidTaskError
- Raised when task data fails validation (e.g., empty title)
- Includes specific validation failure in the error message

### ValidationError
- Base exception for all validation failures
- Contains human-readable error message for CLI output