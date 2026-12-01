import unittest
from datetime import date

from modules.warranties.page import (
    calculate_expiry_date,
    add_months,
    format_time_remaining,
)


class TestWarrantyDateFunctions(unittest.TestCase):

    # calculate_expiry_date

    def test_expiry_date_normal_year(self):
        purchase_date = date(2024, 5, 15)

        result = calculate_expiry_date(
            purchase_date,
            2,
        )

        self.assertEqual(
            result,
            date(2026, 5, 15),
        )

    def test_expiry_date_leap_year(self):
        purchase_date = date(2024, 2, 29)

        result = calculate_expiry_date(
            purchase_date,
            1,
        )

        self.assertEqual(
            result,
            date(2025, 2, 28),
        )

    # add_months

    def test_add_months_month_end(self):
        start_date = date(2025, 1, 31)

        result = add_months(
            start_date,
            1,
        )

        self.assertEqual(
            result,
            date(2025, 2, 28),
        )

    def test_add_months_year_transition(self):
        start_date = date(2025, 11, 30)

        result = add_months(
            start_date,
            3,
        )

        self.assertEqual(
            result,
            date(2026, 2, 28),
        )

    def test_add_months_negative(self):
        start_date = date(2025, 3, 31)

        result = add_months(
            start_date,
            -1,
        )

        self.assertEqual(
            result,
            date(2025, 2, 28),
        )

    # format_time_remaining

    def test_time_remaining_same_day(self):
        today = date(2026, 1, 10)
        expiry_date = date(2026, 1, 10)

        result = format_time_remaining(
            today,
            expiry_date,
        )

        self.assertEqual(
            result,
            "0y 0m 0d restantes",
        )

    def test_time_remaining_one_month(self):
        today = date(2026, 3, 1)
        expiry_date = date(2026, 4, 1)

        result = format_time_remaining(
            today,
            expiry_date,
        )

        self.assertEqual(
            result,
            "0y 1m 0d restantes",
        )

    def test_expired_warranty(self):
        today = date(2026, 1, 10)
        expiry_date = date(2026, 1, 9)

        result = format_time_remaining(
            today,
            expiry_date,
        )

        self.assertEqual(
            result,
            "Expirada",
        )


if __name__ == "__main__":
    unittest.main()