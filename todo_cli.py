#!/usr/bin/env python3
"""
Command-Line Todo Application

A simple CLI tool that allows users to manage their tasks efficiently.
Provides core functionality to create, view, update, and manage tasks
within a single user session. Tasks exist only in memory during runtime
and are not persisted after the program exits.

Usage:
    From the project root directory, run:
    python -m todo_app.cli.main [arguments]

Or install in development mode:
    pip install -e .
    todo-cli [arguments]
"""

if __name__ == "__main__":
    # This file serves as documentation of how to run the application
    # The actual application should be run as a module:
    # python -m todo_app.cli.main
    print("Please run the application as a module from the project root:")
    print("python -m todo_app.cli.main --help")