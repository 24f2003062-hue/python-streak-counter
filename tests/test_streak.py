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

def test_all_non_positive_numbers():
    """Tests a list with no positive numbers, which should result in a streak of 0."""
    assert longest_positive_streak([-1, -5, 0, -2, -10]) == 0

def test_streak_at_the_end():
    """Tests that a streak at the very end of the list is correctly captured."""
    assert longest_positive_streak([1, 2, -5, 4, 5, 6, 7, 8]) == 5
    
def test_zeros_and_negatives_break_streak():
    """Confirms that both 0 and negative numbers reset the streak count."""
    assert longest_positive_streak([1, 2, 0, 3, 4, 5, -1, 6]) == 3

def test_single_element_lists():
    """Tests lists with a single element."""
    assert longest_positive_streak([10]) == 1
    assert longest_positive_streak([-10]) == 0
    assert longest_positive_streak([0]) == 0
