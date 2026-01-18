"""
Task Service

Implements the business logic for managing tasks in memory.
Handles creation, retrieval, updating, and deletion of tasks.
"""

from typing import List, Optional
from todo_app.models.task import Task, validate_task_title, validate_task_description
import threading


class TaskService:
    """
    Service class for managing tasks with in-memory storage.
    Provides methods for all CRUD operations on tasks.
    """

    def __init__(self):
        """Initialize the service with an empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id = 1
        self._lock = threading.Lock()  # Thread safety for ID generation

    def _generate_next_id(self) -> int:
        """
        Generate the next unique ID for a task.

        Returns:
            The next available ID
        """
        with self._lock:
            new_id = self._next_id
            self._next_id += 1
            return new_id

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The task title
            description: Optional task description

        Returns:
            The created Task object with a unique ID
        """
        validate_task_title(title)
        validate_task_description(description)

        new_id = self._generate_next_id()
        task = Task(id=new_id, title=title.strip(), description=description, completed=False)
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the system.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None, completed: Optional[bool] = None) -> Optional[Task]:
        """
        Update an existing task with new values.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            completed: New completion status (optional)

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        # Validate new values if provided
        if title is not None:
            validate_task_title(title)
            task.title = title.strip()
        if description is not None:
            validate_task_description(description)
            task.description = description
        if completed is not None:
            task.completed = completed

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self._tasks.remove(task)
        return True

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        task.completed = False
        return task