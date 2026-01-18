# Command-Line Todo Application

A simple CLI tool that allows users to manage their tasks efficiently. Provides core functionality to create, view, update, and manage tasks within a single user session. Tasks exist only in memory during runtime and are not persisted after the program exits.

## Features

- Add new tasks with title and optional description
- List all tasks with their completion status
- Mark tasks as complete or incomplete
- Update existing tasks
- Delete tasks
- Human-readable error messages

**Note**: Tasks exist only in memory during a single command execution and are not persisted between different command runs.

## Prerequisites

- Python 3.13 or higher

## Installation

1. Clone or download the repository
2. Navigate to the project directory

## Usage

Execute the main CLI application from the project root directory:

```bash
python -m todo_app.cli.main
```

Or install the package in development mode and use the console script:

```bash
pip install -e .
todo-cli --help
```

### Basic Commands

- **Add a task**:
  ```bash
  python todo_cli.py add "Task title" --description "Optional description"
  ```

- **List all tasks**:
  ```bash
  python todo_cli.py list
  ```

- **Mark task as complete**:
  ```bash
  python todo_cli.py complete <task_id>
  ```

- **Mark task as incomplete**:
  ```bash
  python todo_cli.py incomplete <task_id>
  ```

- **Update a task**:
  ```bash
  python todo_cli.py update <task_id> --title "New title" --description "New description"
  ```

- **Delete a task**:
  ```bash
  python todo_cli.py delete <task_id>
  ```

### Example Usage

```bash
# Add a new task
python todo_cli.py add "Buy groceries" --description "Milk, bread, eggs"

# List all tasks
python todo_cli.py list

# Mark task with ID 1 as complete
python todo_cli.py complete 1

# Update task with ID 1
python todo_cli.py update 1 --title "Buy groceries - urgent" --description "Milk, bread, eggs, cheese"

# Delete task with ID 1
python todo_cli.py delete 1
```

### Help

Get help for any command:

```bash
python todo_cli.py --help
python todo_cli.py add --help
python todo_cli.py list --help
```

## Architecture

The application follows a clear separation of concerns:

- **Models**: Define the data structures (Task model)
- **Services**: Handle business logic (TaskService)
- **CLI**: Handle user interface and command parsing

## Constraints

- Tasks exist only during runtime and are not persisted after program exit
- Single-user CLI interaction only
- Maximum of 1000 tasks supported in memory
- Memory usage under 100MB for up to 1000 tasks