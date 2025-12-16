"""Input sanitization utilities for the CLI Todo Application.

This module provides functions to sanitize user input against shell metacharacters
and control characters to prevent command injection and other security issues.
"""

import re
from typing import Optional


def sanitize_input(input_str: Optional[str], allow_newlines: bool = False) -> Optional[str]:
    """Sanitize input string against shell metacharacters and control characters.

    Args:
        input_str: The input string to sanitize (can be None)
        allow_newlines: Whether to allow newline characters in the input

    Returns:
        Sanitized string with dangerous characters removed or escaped, or None if input was None

    Raises:
        ValueError: If the input contains dangerous patterns that cannot be safely sanitized
    """
    if input_str is None:
        return None

    # Check for dangerous patterns that should not be allowed
    # These are the real shell injection vectors we need to protect against
    dangerous_patterns = [
        r';',  # Command separator
        r'&&', # Logical AND
        r'\|\|', # Logical OR (escaped |)
        r'\|',  # Pipe
        r'\$\(.+\)',  # Command substitution with $()
        r'`.*`',  # Command substitution with backticks
        r'\\[;&\|\$`]',  # Escaped shell metacharacters
        r'\x00',  # Null bytes
    ]

    for pattern in dangerous_patterns:
        if re.search(pattern, input_str):
            raise ValueError(f"Input contains dangerous characters or patterns: {pattern}")

    # Remove or escape control characters (except newlines if allowed)
    if allow_newlines:
        # Keep newlines but remove other control characters
        sanitized = ''.join(char for char in input_str if ord(char) >= 32 or char == '\n')
    else:
        # Remove all control characters
        sanitized = ''.join(char for char in input_str if ord(char) >= 32)

    return sanitized


def validate_and_sanitize_task_title(title: str) -> str:
    """Validate and sanitize a task title.

    Args:
        title: The task title to validate and sanitize

    Returns:
        Sanitized and validated title

    Raises:
        ValueError: If the title is empty after sanitization or contains dangerous patterns
    """
    if not title:
        raise ValueError("Task title cannot be empty")

    # Sanitize the title
    sanitized_title = sanitize_input(title)

    if sanitized_title is None:
        raise ValueError("Task title cannot be None")

    # Strip leading/trailing whitespace after sanitization
    stripped_title = sanitized_title.strip()

    if not stripped_title:
        raise ValueError("Task title cannot be empty after sanitization")

    return stripped_title


def validate_and_sanitize_task_description(description: Optional[str]) -> Optional[str]:
    """Validate and sanitize a task description.

    Args:
        description: The task description to validate and sanitize (can be None)

    Returns:
        Sanitized and validated description, or None if input was None

    Raises:
        ValueError: If the description contains dangerous patterns
    """
    if description is None:
        return None

    # Sanitize the description allowing newlines
    sanitized_desc = sanitize_input(description, allow_newlines=True)

    return sanitized_desc


def validate_and_sanitize_task_id(task_id_str: str) -> int:
    """Validate and sanitize a task ID string.

    Args:
        task_id_str: The task ID as a string

    Returns:
        Validated integer task ID

    Raises:
        ValueError: If the task ID is not a positive integer
    """
    if not task_id_str:
        raise ValueError("Task ID cannot be empty")

    # Sanitize the ID string (should only contain digits after sanitization)
    sanitized_id_str = sanitize_input(task_id_str)

    if sanitized_id_str is None:
        raise ValueError("Task ID cannot be None")

    # Check that the sanitized string contains only digits
    if not sanitized_id_str.isdigit():
        raise ValueError(f"Task ID must be a positive integer, got: {sanitized_id_str}")

    task_id = int(sanitized_id_str)

    if task_id <= 0:
        raise ValueError(f"Task ID must be a positive integer, got: {task_id}")

    return task_id