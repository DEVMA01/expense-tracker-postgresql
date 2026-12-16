import unittest

from validation import validate_expense_id, validate_amount, validate_description, validate_date
from datetime import datetime


class TestExpenseIDValidation(unittest.TestCase):

    def test_valid_expense_id(self):

        result = validate_expense_id("5")
        self.assertTrue(result)

    def test_invalid_expense_id(self):
        result = validate_expense_id("abc")

        self.assertFalse(result)

    def test_zero_expense_id(self):
        result = validate_expense_id("0")

        self.assertFalse(result)

    def test_decimal_expense_id(self):
        result = validate_expense_id("5.5")

        self.assertFalse(result)

    def test_negative_expense_id(self):
        result = validate_expense_id("-3")

        self.assertFalse(result)


class TestAmountValidation(unittest.TestCase):

    def test_valid_amount(self):
        self.assertTrue(validate_amount("5000"))

    def test_zero_amount(self):
        self.assertFalse(validate_amount("0"))

    def test_negative_amount(self):
        self.assertFalse(validate_amount("-500"))

    def test_invalid_amount(self):
        self.assertFalse(validate_amount("abc"))

    def test_decimal_amount(self):
        self.assertTrue(validate_amount("2500.50"))

    def test_nan_amount(self):
        self.assertFalse(validate_amount("NaN"))


class TestDescriptionValidation(unittest.TestCase):

    def test_valid_description(self):
        self.assertEqual(
            validate_description("Internet subscription"),
            "Internet subscription"
        )

    def test_description_with_whitespace(self):
        self.assertEqual(
            validate_description("  Internet subscription  "),
            "Internet subscription"
        )

    def test_empty_description(self):
        self.assertFalse(validate_description(""))

    def test_whitespace_description(self):
        self.assertFalse(validate_description("   "))

    def test_none_description(self):
        self.assertFalse(validate_description(None))


class TestDateValidation(unittest.TestCase):

    def test_valid_date(self):
        self.assertEqual(
            validate_date("2026-12-16"),
            datetime(2026, 12, 16).date()
        )

    def test_invalid_date_format(self):
        self.assertFalse(validate_date("16-12-2026"))

    def test_invalid_month(self):
        self.assertFalse(validate_date("2026-15-16"))

    def test_impossible_date(self):
        self.assertFalse(validate_date("2026-02-30"))

    def test_invalid_date_text(self):
        self.assertFalse(validate_date("hello"))


if __name__ == "__main__":
    unittest.main()
