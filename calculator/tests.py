# calculator/tests.py

import unittest # Import the unittest module for testing
from pkg.calculator import Calculator # Import the Calculator class


class TestCalculator(unittest.TestCase):
    def setUp(self) -> None:
        # Set up a new Calculator instance before each test
        self.calculator = Calculator()

    def test_addition(self) -> None:
        # Test addition operation
        result = self.calculator.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self) -> None:
        # Test subtraction operation
        result = self.calculator.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self) -> None:
        # Test multiplication operation
        result = self.calculator.evaluate("3 * 4")
        self.assertEqual(result, 12)

    def test_division(self) -> None:
        # Test division operation
        result = self.calculator.evaluate("10 / 2")
        self.assertEqual(result, 5)

    def test_nested_expression(self) -> None:
        # Test nested expression (multiplication and addition)
        result = self.calculator.evaluate("3 * 4 + 5")
        self.assertEqual(result, 17)

    def test_complex_expression(self) -> None:
        # Test a more complex expression with multiple operations
        result = self.calculator.evaluate("2 * 3 - 8 / 2 + 5")
        self.assertEqual(result, 7)

    def test_empty_expression(self) -> None:
        # Test evaluating an empty expression
        result = self.calculator.evaluate("")
        self.assertIsNone(result)

    def test_invalid_operator(self) -> None:
        # Test handling of an invalid operator, expecting a ValueError
        with self.assertRaises(ValueError):
            self.calculator.evaluate("$ 3 5")

    def test_not_enough_operands(self) -> None:
        # Test handling of insufficient operands, expecting a ValueError
        with self.assertRaises(ValueError):
            self.calculator.evaluate("+ 3")


if __name__ == "__main__":
    # Run all tests when the script is executed directly
    unittest.main()