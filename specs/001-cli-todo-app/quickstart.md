# Quickstart Guide: Command-Line Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager (if using virtual environment)

## Setup
1. Clone or download the repository
2. Navigate to the project directory
3. (Optional) Create a virtual environment using UV:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the Application
Execute the main CLI application:
```bash
python todo_cli.py
```

## Basic Commands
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

## Example Usage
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

## Help
Get help for any command:
```bash
python todo_cli.py --help
python todo_cli.py add --help
python todo_cli.py list --help
```