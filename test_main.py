"""Unit tests for calculate_order_total in main.py."""

import unittest

from main import calculate_order_total


class TestCalculateOrderTotalAI(unittest.TestCase):
    """Initial AI-generated unit tests for calculate_order_total."""

    def test_valid_order_with_discount_and_tax(self) -> None:
        result = calculate_order_total([25.0, 15.5, 9.5], discount_percent=10, tax_percent=8)
        self.assertEqual(
            result,
            {
                "item_count": 3,
                "subtotal": 50.0,
                "discount_amount": 5.0,
                "tax_amount": 3.6,
                "final_total": 48.6,
            },
        )

    def test_default_discount_and_tax_are_zero(self) -> None:
        result = calculate_order_total([10.0, 20.0])
        self.assertEqual(result["subtotal"], 30.0)
        self.assertEqual(result["discount_amount"], 0.0)
        self.assertEqual(result["tax_amount"], 0.0)
        self.assertEqual(result["final_total"], 30.0)

    def test_full_hundred_percent_discount(self) -> None:
        result = calculate_order_total([40.0, 10.0], discount_percent=100, tax_percent=10)
        self.assertEqual(result["discount_amount"], 50.0)
        self.assertEqual(result["tax_amount"], 0.0)
        self.assertEqual(result["final_total"], 0.0)

    def test_empty_prices_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_order_total([])

    def test_negative_price_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_order_total([10.0, -5.0])

    def test_invalid_discount_range_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            calculate_order_total([10.0], discount_percent=-1)
        with self.assertRaises(ValueError):
            calculate_order_total([10.0], discount_percent=105)

    def test_non_numeric_price_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            calculate_order_total(["10.00"])


if __name__ == "__main__":
    unittest.main()
