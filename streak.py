# streak.py
from typing import List

def longest_positive_streak(nums: List[int]) -> int:
    """
    Calculates the length of the longest run of consecutive values
    strictly greater than 0.

    An empty list returns 0. Non-positive numbers (0 or negatives)
    break the streak.

    Args:
        nums: A list of integers.

    Returns:
        The length of the longest positive streak.
    """
    if not nums:
        return 0

    max_streak = 0
    current_streak = 0

    for num in nums:
        if num > 0:
            current_streak += 1
        else:
            max_streak = max(max_streak, current_streak)
            current_streak = 0
    
    max_streak = max(max_streak, current_streak)

    return max_streak
