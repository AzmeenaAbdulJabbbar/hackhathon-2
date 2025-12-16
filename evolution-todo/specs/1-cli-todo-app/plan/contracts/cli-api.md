# CLI API Contract: Todo Application

## Command Structure
```
todo <command> [arguments] [options]
```

## Available Commands

### Add Command
```
todo add <title> [description]
```
- **Purpose**: Create a new task
- **Arguments**:
  - `title` (required): Task title (string, non-empty after stripping)
  - `description` (optional): Task description (string)
- **Success Output**:
  ```
  Task added successfully
  ID: <id>
  Title: <title>
  Description: <description>
  Status: incomplete
  ```
- **Error Output**: Error message to stderr with appropriate exit code
- **Validation**: Title must not be empty or whitespace-only

### List Command
```
todo list
```
- **Purpose**: Display all tasks with their status
- **Arguments**: None
- **Success Output**:
  ```
  ID  | Status | Title                 | Description
  ----|--------|-----------------------|------------
  1   | ○      | Sample task           | Description here
  2   | ✓      | Completed task        |
  ```
- **Empty List Output**: "No tasks found"
- **Error Output**: Error message to stderr with appropriate exit code

### Update Command
```
todo update <id> <new_title> [new_description]
```
- **Purpose**: Update an existing task's title and description
- **Arguments**:
  - `id` (required): Task ID (positive integer)
  - `new_title` (required): New task title (string, non-empty after stripping)
  - `new_description` (optional): New task description (string)
- **Success Output**: Success confirmation with updated task details
- **Error Output**: Error message to stderr with appropriate exit code
- **Validation**: Task ID must exist, title must not be empty

### Complete Command
```
todo complete <id>
```
- **Purpose**: Mark a task as complete
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Success Output**: Success confirmation with task details
- **Error Output**: Error message to stderr with appropriate exit code
- **Validation**: Task ID must exist

### Incomplete Command
```
todo incomplete <id>
```
- **Purpose**: Mark a task as incomplete
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Success Output**: Success confirmation with task details
- **Error Output**: Error message to stderr with appropriate exit code
- **Validation**: Task ID must exist

### Delete Command
```
todo delete <id>
```
- **Purpose**: Remove a task from the list
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Success Output**: Success confirmation
- **Error Output**: Error message to stderr with appropriate exit code
- **Validation**: Task ID must exist

### Help Command
```
todo --help
todo -h
todo [command] --help
```
- **Purpose**: Display help information
- **Arguments**: Optional command name
- **Output**: Help text formatted according to argparse standards

## Exit Codes
- `0`: Success
- `1`: General error
- `2`: Command-line usage error
- `3`: Validation error (e.g., invalid task ID, empty title)

## Error Message Format
All error messages follow the format:
```
Error: [descriptive error message]
```

## Validation Rules
1. **Task ID**: Must be a positive integer that exists in the task store
2. **Task Title**: Must not be empty or contain only whitespace after stripping
3. **Task Description**: Can be empty or None
4. **Command Arguments**: Must match expected types and quantities

## Data Format
- Task ID: Integer (positive)
- Task Title: String (non-empty after stripping)
- Task Description: String or None
- Task Status: Boolean (False = incomplete, True = complete)