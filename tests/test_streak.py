# tests/test_streak.py
import pytest
from streak import longest_positive_streak

def test_empty_list():
    """Tests that an empty list correctly returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_example_from_brief():
    """Tests the primary example case to ensure the longest of multiple streaks is returned."""
    assert longest_positive_streak([2, 3, -1, 5, 6, 7, 0, 4]) == 3

def test_all_positive_numbers():
    """Tests a list that contains only positive numbers."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

# ... (and the rest of the tests) ...
