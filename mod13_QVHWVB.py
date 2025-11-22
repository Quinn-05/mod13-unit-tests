import unittest
from datetime import datetime

def validate_symbol(symbol):
    if not isinstance(symbol, str):
        return False
    if len(symbol) < 1 or len(symbol) > 7:
        return False
    if not symbol.isalpha():
        return False
    return symbol.isupper()

def validate_chart_type(chart_type):
    if not isinstance(chart_type, str):
        return False
    if len(chart_type) != 1:
        return False
    if not chart_type.isdigit():
        return False
    return chart_type in ("1", "2")

def validate_time_series(time_series):
    if not isinstance(time_series, str):
        return False
    if len(time_series) != 1:
        return False
    if not time_series.isdigit():
        return False
    return time_series in ("1", "2", "3", "4")

def validate_date(date_str):
    if not isinstance(date_str, str):
        return False
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

class TestInputs(unittest.TestCase):
    def test_symbol_valid(self):
        self.assertTrue(validate_symbol("AAPL"))
        self.assertTrue(validate_symbol("A"))
        self.assertTrue(validate_symbol("ABCDEFG"))

    def test_symbol_invalid(self):
        self.assertFalse(validate_symbol(""))
        self.assertFalse(validate_symbol("aapl"))
        self.assertFalse(validate_symbol("AAPL1"))
        self.assertFalse(validate_symbol("ABCDEFGH"))

    def test_chart_type_valid(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_chart_type_invalid(self):
        self.assertFalse(validate_chart_type("0"))
        self.assertFalse(validate_chart_type("3"))
        self.assertFalse(validate_chart_type("12"))
        self.assertFalse(validate_chart_type("a"))

    def test_time_series_valid(self):
        for v in ["1", "2", "3", "4"]:
            self.assertTrue(validate_time_series(v))

    def test_time_series_invalid(self):
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("5"))
        self.assertFalse(validate_time_series("10"))
        self.assertFalse(validate_time_series("a"))

    def test_date_valid(self):
        self.assertTrue(validate_date("2024-01-01"))
        self.assertTrue(validate_date("2023-12-31"))

    def test_date_invalid(self):
        self.assertFalse(validate_date("2024/01/01"))
        self.assertFalse(validate_date("2024-13-01"))
        self.assertFalse(validate_date("2024-02-30"))
        self.assertFalse(validate_date(""))

if __name__ == "__main__":
    unittest.main()
