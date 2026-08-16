"""Utility functions for the Image Describer application."""

import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)


def format_greeting(name: str, intensity: int) -> str:
    """Generate a greeting message based on name and intensity.

    Args:
        name: User's name
        intensity: Repetition intensity (1-10)

    Returns:
        Formatted greeting string
    """
    if not name or intensity < 1:
        return ""
    greeting = f"Hello, {name}!"
    return greeting * intensity


def format_files_info(file_count: int) -> str:
    """Generate file upload information message.

    Args:
        file_count: Number of uploaded files

    Returns:
        Formatted file info string
    """
    if file_count == 0:
        return "No files uploaded."
    elif file_count == 1:
        return "1 file uploaded."
    else:
        return f"{file_count} files uploaded."


def format_result(greeting: str, files_info: str, caption: str) -> str:
    """Combine greeting, file info, and caption into a single result string.

    Args:
        greeting: Greeting message
        files_info: File information
        caption: Image caption

    Returns:
        Formatted result string
    """
    parts = []
    if greeting:
        parts.append(greeting)
    if files_info:
        parts.append(files_info)
    if caption:
        parts.append(f"Caption: {caption}")
    return "\n".join(parts)


def get_top_predictions(
    confidences: dict,
    num_top: int = 3
) -> dict:
    """Extract top N predictions from confidence dictionary.

    Args:
        confidences: Dictionary mapping labels to confidence scores
        num_top: Number of top predictions to return

    Returns:
        Dictionary with top predictions
    """
    sorted_items = sorted(
        confidences.items(),
        key=lambda x: x[1],
        reverse=True
    )
    return dict(sorted_items[:num_top])
