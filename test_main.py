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


class TestCalculateOrderTotalEdgeCases(unittest.TestCase):
    """Additional edge-case tests added after reviewing AI-generated tests."""

    def test_zero_price_free_item_is_allowed(self) -> None:
        result = calculate_order_total([0.0, 20.0], discount_percent=10, tax_percent=5)
        self.assertEqual(result["item_count"], 2)
        self.assertEqual(result["subtotal"], 20.0)
        self.assertEqual(result["discount_amount"], 2.0)
        self.assertEqual(result["tax_amount"], 0.9)
        self.assertEqual(result["final_total"], 18.9)

    def test_boolean_inputs_raise_type_error(self) -> None:
        with self.assertRaises(TypeError):
            calculate_order_total([True])
        with self.assertRaises(TypeError):
            calculate_order_total([10.0], discount_percent=False)
        with self.assertRaises(TypeError):
            calculate_order_total([10.0], tax_percent=True)

    def test_non_finite_floats_raise_value_error(self) -> None:
        for bad_float in [float("nan"), float("inf"), float("-inf")]:
            with self.subTest(bad_float=bad_float):
                with self.assertRaises(ValueError):
                    calculate_order_total([bad_float])
                with self.assertRaises(ValueError):
                    calculate_order_total([10.0], discount_percent=bad_float)
                with self.assertRaises(ValueError):
                    calculate_order_total([10.0], tax_percent=bad_float)

    def test_invalid_prices_container_types_raise_type_error(self) -> None:
        for invalid_container in ["123", None, 100, {10.0, 20.0}]:
            with self.subTest(invalid_container=invalid_container):
                with self.assertRaises(TypeError):
                    calculate_order_total(invalid_container)  # type: ignore[arg-type]

    def test_tuple_of_prices_is_supported(self) -> None:
        result = calculate_order_total((12.5, 7.5))
        self.assertEqual(result["item_count"], 2)
        self.assertEqual(result["subtotal"], 20.0)
        self.assertEqual(result["final_total"], 20.0)

    def test_tax_boundary_and_invalid_tax_range(self) -> None:
        max_tax = calculate_order_total([50.0], tax_percent=100)
        self.assertEqual(max_tax["tax_amount"], 50.0)
        self.assertEqual(max_tax["final_total"], 100.0)

        with self.assertRaises(ValueError):
            calculate_order_total([50.0], tax_percent=-0.01)
        with self.assertRaises(ValueError):
            calculate_order_total([50.0], tax_percent=100.01)

    def test_floating_point_precision_rounds_to_two_decimals(self) -> None:
        result = calculate_order_total([0.1, 0.2])
        self.assertEqual(result["subtotal"], 0.3)
        self.assertEqual(result["final_total"], 0.3)


if __name__ == "__main__":
    unittest.main()
