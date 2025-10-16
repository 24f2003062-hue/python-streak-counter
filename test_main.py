import unittest
from datetime import date, timedelta
from main import get_streak


class TestGetStreak(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(get_streak([]), 0)

    def test_single_date(self):
        self.assertEqual(get_streak([date.today()]), 1)

    def test_two_consecutive_dates(self):
        today = date.today()
        dates = [today, today - timedelta(days=1)]
        self.assertEqual(get_streak(dates), 2)

    def test_three_consecutive_dates(self):
        today = date.today()
        dates = [today, today - timedelta(days=1), today - timedelta(days=2)]
        self.assertEqual(get_streak(dates), 3)

    def test_dates_with_gap(self):
        today = date.today()
        dates = [today, today - timedelta(days=1), today - timedelta(days=3)]
        self.assertEqual(get_streak(dates), 2)

    def test_unsorted_dates(self):
        today = date.today()
        dates = [today - timedelta(days=2), today, today - timedelta(days=1)]
        self.assertEqual(get_streak(dates), 3)

    def test_duplicate_dates(self):
        today = date.today()
        dates = [today, today, today - timedelta(days=1)]
        self.assertEqual(get_streak(dates), 2)


if __name__ == "__main__":
    unittest.main()