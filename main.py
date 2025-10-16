from datetime import date


def get_streak(dates: list[date]) -> int:
    """
    Calculates the longest consecutive streak of dates.

    Args:
        dates: A list of dates.

    Returns:
        The length of the longest streak.
    """
    if not dates:
        return 0

    unique_dates = sorted(list(set(dates)))

    if len(unique_dates) <= 1:
        return len(unique_dates)

    longest_streak = 0
    current_streak = 1

    for i in range(len(unique_dates) - 1):
        if (unique_dates[i+1] - unique_dates[i]).days == 1:
            current_streak += 1
        else:
            if current_streak > longest_streak:
                longest_streak = current_streak
            current_streak = 1

    if current_streak > longest_streak:
        longest_streak = current_streak

    return longest_streak