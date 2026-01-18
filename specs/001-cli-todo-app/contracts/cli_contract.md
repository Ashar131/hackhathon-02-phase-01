# API Contract: Command-Line Todo Application

## CLI Commands Interface

### Add Task Command
- **Command**: `todo_cli.py add <title> [--description DESCRIPTION]`
- **Parameters**:
  - `title` (required): String, task title
  - `--description` (optional): String, task description
- **Success Response**: Task created with unique ID
- **Error Responses**:
  - Title is empty: "Error: Task title cannot be empty"
  - Invalid parameters: "Error: Invalid parameters provided"

### List Tasks Command
- **Command**: `todo_cli.py list`
- **Parameters**: None
- **Success Response**: List of all tasks with ID, title, status, and description
- **Error Responses**: None (empty list if no tasks exist)

### Complete Task Command
- **Command**: `todo_cli.py complete <task_id>`
- **Parameters**:
  - `task_id` (required): Integer, unique task identifier
- **Success Response**: Task marked as complete
- **Error Responses**:
  - Task not found: "Error: Task with ID <task_id> not found"
  - Invalid ID: "Error: Invalid task ID provided"

### Incomplete Task Command
- **Command**: `todo_cli.py incomplete <task_id>`
- **Parameters**:
  - `task_id` (required): Integer, unique task identifier
- **Success Response**: Task marked as incomplete
- **Error Responses**:
  - Task not found: "Error: Task with ID <task_id> not found"
  - Invalid ID: "Error: Invalid task ID provided"

### Update Task Command
- **Command**: `todo_cli.py update <task_id> [--title TITLE] [--description DESCRIPTION]`
- **Parameters**:
  - `task_id` (required): Integer, unique task identifier
  - `--title` (optional): String, new task title
  - `--description` (optional): String, new task description
- **Success Response**: Task updated successfully
- **Error Responses**:
  - Task not found: "Error: Task with ID <task_id> not found"
  - Invalid ID: "Error: Invalid task ID provided"
  - Title is empty: "Error: Task title cannot be empty"

### Delete Task Command
- **Command**: `todo_cli.py delete <task_id>`
- **Parameters**:
  - `task_id` (required): Integer, unique task identifier
- **Success Response**: Task deleted successfully
- **Error Responses**:
  - Task not found: "Error: Task with ID <task_id> not found"
  - Invalid ID: "Error: Invalid task ID provided"