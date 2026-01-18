"""
CLI Interface for the Todo Application

Implements the command-line interface using argparse.
"""

import argparse
import sys
from typing import Optional
from todo_app.services.task_service import TaskService


class TodoCLI:
    """
    Command-line interface for the Todo application.
    """

    def __init__(self):
        """Initialize the CLI with a task service."""
        self.task_service = TaskService()

    def run(self, args: Optional[list] = None):
        """
        Run the CLI application.

        Args:
            args: Optional list of arguments for testing purposes
        """
        parser = argparse.ArgumentParser(
            description="Command-line Todo Application",
            prog="todo_cli.py"
        )
        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("title", help="Task title")
        add_parser.add_argument("--description", "-d", help="Task description")

        # List command
        list_parser = subparsers.add_parser("list", help="List all tasks")

        # Complete command
        complete_parser = subparsers.add_parser("complete", help="Mark task as complete")
        complete_parser.add_argument("task_id", type=int, help="ID of the task to mark complete")

        # Incomplete command
        incomplete_parser = subparsers.add_parser("incomplete", help="Mark task as incomplete")
        incomplete_parser.add_argument("task_id", type=int, help="ID of the task to mark incomplete")

        # Update command
        update_parser = subparsers.add_parser("update", help="Update a task")
        update_parser.add_argument("task_id", type=int, help="ID of the task to update")
        update_parser.add_argument("--title", help="New task title")
        update_parser.add_argument("--description", "-d", help="New task description")

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("task_id", type=int, help="ID of the task to delete")

        # Parse arguments
        if args is None:
            parsed_args = parser.parse_args()
        else:
            parsed_args = parser.parse_args(args)

        # Execute the appropriate command
        if parsed_args.command == "add":
            self.handle_add(parsed_args)
        elif parsed_args.command == "list":
            self.handle_list()
        elif parsed_args.command == "complete":
            self.handle_complete(parsed_args)
        elif parsed_args.command == "incomplete":
            self.handle_incomplete(parsed_args)
        elif parsed_args.command == "update":
            self.handle_update(parsed_args)
        elif parsed_args.command == "delete":
            self.handle_delete(parsed_args)
        else:
            parser.print_help()

    def handle_add(self, args):
        """
        Handle the add command.

        Args:
            args: Parsed arguments from argparse
        """
        try:
            if not args.title or not args.title.strip():
                print("Error: Task title cannot be empty", file=sys.stderr)
                sys.exit(1)

            task = self.task_service.add_task(args.title.strip(), args.description)
            print(f"Task added successfully with ID {task.id}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error adding task: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_list(self):
        """Handle the list command."""
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print("ID\tStatus\tTitle\tDescription")
        print("--\t------\t-----\t-----------")
        for task in tasks:
            status = "✓" if task.completed else "○"
            description = task.description if task.description else ""
            print(f"{task.id}\t{status}\t{task.title}\t{description}")

    def handle_complete(self, args):
        """
        Handle the complete command.

        Args:
            args: Parsed arguments from argparse
        """
        try:
            task = self.task_service.mark_task_complete(args.task_id)
            if task:
                print(f"Task {args.task_id} marked as complete")
            else:
                print(f"Error: Task with ID {args.task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error completing task: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_incomplete(self, args):
        """
        Handle the incomplete command.

        Args:
            args: Parsed arguments from argparse
        """
        try:
            task = self.task_service.mark_task_incomplete(args.task_id)
            if task:
                print(f"Task {args.task_id} marked as incomplete")
            else:
                print(f"Error: Task with ID {args.task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error marking task as incomplete: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_update(self, args):
        """
        Handle the update command.

        Args:
            args: Parsed arguments from argparse
        """
        try:
            # At least one field must be provided for update
            if args.title is None and args.description is None:
                print("Error: At least one field (title or description) must be provided for update", file=sys.stderr)
                sys.exit(1)

            task = self.task_service.update_task(args.task_id, args.title, args.description)
            if task:
                print(f"Task {args.task_id} updated successfully")
            else:
                print(f"Error: Task with ID {args.task_id} not found", file=sys.stderr)
                sys.exit(1)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error updating task: {e}", file=sys.stderr)
            sys.exit(1)

    def handle_delete(self, args):
        """
        Handle the delete command.

        Args:
            args: Parsed arguments from argparse
        """
        try:
            success = self.task_service.delete_task(args.task_id)
            if success:
                print(f"Task {args.task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {args.task_id} not found", file=sys.stderr)
                sys.exit(1)
        except Exception as e:
            print(f"Error deleting task: {e}", file=sys.stderr)
            sys.exit(1)


def main():
    """Main entry point for the CLI application."""
    cli = TodoCLI()
    cli.run()