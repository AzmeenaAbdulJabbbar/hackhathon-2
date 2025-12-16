"""
Task data model for the CLI Todo Application.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with the following attributes:
    - id: unique identifier for the task
    - title: required title of the task
    - description: optional description of the task
    - is_completed: boolean indicating if the task is completed (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    is_completed: bool = False