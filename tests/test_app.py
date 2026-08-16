"""Unit tests for the Image Describer application."""

import pytest
from src.utils import format_greeting, format_files_info, format_result, get_top_predictions


class TestFormatting:
    """Tests for formatting utility functions."""

    def test_format_greeting_with_name_and_intensity(self):
        """Test greeting formatting with valid inputs."""
        result = format_greeting("Alice", 2)
        assert result == "Hello, Alice!Hello, Alice!"

    def test_format_greeting_empty_name(self):
        """Test greeting with empty name."""
        result = format_greeting("", 1)
        assert result == ""

    def test_format_greeting_zero_intensity(self):
        """Test greeting with zero intensity."""
        result = format_greeting("Bob", 0)
        assert result == ""

    def test_format_files_info_no_files(self):
        """Test file info with no files."""
        result = format_files_info(0)
        assert result == "No files uploaded."

    def test_format_files_info_one_file(self):
        """Test file info with one file."""
        result = format_files_info(1)
        assert result == "1 file uploaded."

    def test_format_files_info_multiple_files(self):
        """Test file info with multiple files."""
        result = format_files_info(5)
        assert result == "5 files uploaded."

    def test_format_result_all_parts(self):
        """Test result formatting with all parts."""
        result = format_result("Hello!", "2 files uploaded.", "A cat")
        assert "Hello!" in result
        assert "2 files uploaded." in result
        assert "A cat" in result

    def test_get_top_predictions(self):
        """Test extracting top predictions."""
        confidences = {
            "cat": 0.9,
            "dog": 0.05,
            "bird": 0.03,
            "fish": 0.02,
        }
        top = get_top_predictions(confidences, 2)
        assert len(top) == 2
        assert "cat" in top
        assert "dog" in top
        assert top["cat"] == 0.9


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
