import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from calculator_core import calculate, format_result


class TestCalculator(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(calculate("3 + 4 * 2"), 11)
        self.assertEqual(calculate("(3 + 4) * 2"), 14)
        self.assertEqual(calculate("10 / 4"), 2.5)

    def test_power_and_symbols(self):
        self.assertEqual(calculate("2 ^ 10"), 1024)
        self.assertEqual(calculate("6 × 7"), 42)
        self.assertEqual(calculate("84 ÷ 2"), 42)

    def test_negative_and_modulo(self):
        self.assertEqual(calculate("-5 + 3"), -2)
        self.assertEqual(calculate("10 % 3"), 1)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("1 / 0")

    def test_code_injection_rejected(self):
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('echo hacked')")

    def test_format_result(self):
        self.assertEqual(format_result(42.0), "42")
        self.assertEqual(format_result(2.5000000001), "2.5")


if __name__ == "__main__":
    unittest.main()
