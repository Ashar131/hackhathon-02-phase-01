"""
Task Model

Represents a single task in the todo application with id, title, description, and completion status.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a task with required fields: id, title, and completion status.
    Description is optional.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")
        if self.description and len(self.description) > 1000:
            raise ValueError("Task description must not exceed 1000 characters")
        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")


def validate_task_title(title: str) -> bool:
    """
    Validate that the task title is not empty or contain only whitespace.

    Args:
        title: The title to validate

    Returns:
        True if valid, raises ValueError if invalid
    """
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty or contain only whitespace")
    return True


def validate_task_description(description: Optional[str]) -> bool:
    """
    Validate that the task description does not exceed 1000 characters.

    Args:
        description: The description to validate (can be None)

    Returns:
        True if valid, raises ValueError if invalid
    """
    if description and len(description) > 1000:
        raise ValueError("Task description must not exceed 1000 characters")
    return True


def validate_task_id(task_id: int) -> bool:
    """
    Validate that the task ID is a positive integer.

    Args:
        task_id: The ID to validate

    Returns:
        True if valid, raises ValueError if invalid
    """
    if task_id <= 0:
        raise ValueError("Task ID must be a positive integer")
    return True