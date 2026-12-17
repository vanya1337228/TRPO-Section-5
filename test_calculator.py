import unittest

from calculator import add, multiply


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(7, 5), 12)

    def test_add_negative(self):
        self.assertEqual(add(-8, 3), -5)

    def test_multiply(self):
        self.assertEqual(multiply(7, 5), 35)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(15, 0), 0)

    def test_multiply_two_negatives(self):
        self.assertEqual(multiply(-3, -4), 12)


if __name__ == "__main__":
    unittest.main()
