"""Order Total Calculator CLI for Internship Task 5 (Tests First With AI)."""

import argparse
import math


def _validate_numeric(value: object, label: str) -> float:
    """Validate that value is a finite int or float (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{label} must be a numeric value (int or float).")

    numeric = float(value)
    if not math.isfinite(numeric):
        raise ValueError(f"{label} must be a finite number.")
    return numeric


def calculate_order_total(
    prices: list[float] | tuple[float, ...],
    discount_percent: float = 0.0,
    tax_percent: float = 0.0,
) -> dict[str, int | float]:
    """Calculate subtotal, discount, tax, and final payable total for an order.

    Business rules:
    - prices must be a non-empty list or tuple of numbers >= 0.
    - discount_percent and tax_percent must be numbers between 0 and 100 inclusive.
    - Tax is applied after subtracting the discount from the subtotal.
    """
    if not isinstance(prices, (list, tuple)):
        raise TypeError("prices must be a list or tuple of numbers.")
    if len(prices) == 0:
        raise ValueError("prices cannot be empty.")

    validated_prices: list[float] = []
    for index, raw_price in enumerate(prices):
        price = _validate_numeric(raw_price, f"prices[{index}]")
        if price < 0:
            raise ValueError(f"prices[{index}] cannot be negative.")
        validated_prices.append(price)

    discount = _validate_numeric(discount_percent, "discount_percent")
    if discount < 0 or discount > 100:
        raise ValueError("discount_percent must be between 0 and 100.")

    tax = _validate_numeric(tax_percent, "tax_percent")
    if tax < 0 or tax > 100:
        raise ValueError("tax_percent must be between 0 and 100.")

    subtotal = sum(validated_prices)
    discount_amount = subtotal * (discount / 100.0)
    discounted_subtotal = subtotal - discount_amount
    tax_amount = discounted_subtotal * (tax / 100.0)
    final_total = discounted_subtotal + tax_amount

    return {
        "item_count": len(validated_prices),
        "subtotal": round(subtotal, 2),
        "discount_amount": round(discount_amount, 2),
        "tax_amount": round(tax_amount, 2),
        "final_total": round(final_total, 2),
    }


def run_demo() -> None:
    """Run a quick non-interactive example calculation."""
    sample_prices = [25.00, 15.50, 9.50]
    result = calculate_order_total(sample_prices, discount_percent=10, tax_percent=8)

    print("=== Order Total Calculator Demo ===")
    print(f"Item Prices     : {sample_prices}")
    print(f"Item Count      : {result['item_count']}")
    print(f"Subtotal        : ${result['subtotal']:.2f}")
    print(f"Discount (10%)  : -${result['discount_amount']:.2f}")
    print(f"Tax (8%)        : +${result['tax_amount']:.2f}")
    print(f"Final Total     : ${result['final_total']:.2f}")


def main() -> None:
    """Run demo mode or prompt the user for order values."""
    parser = argparse.ArgumentParser(description="Order Total Calculator")
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a sample calculation and exit.",
    )
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    print("Welcome to the Order Total Calculator!")
    raw_prices = input("Enter item prices separated by commas (e.g., 10, 25.50): ")
    raw_discount = input("Enter discount percent (0-100, default 0): ").strip()
    raw_tax = input("Enter tax percent (0-100, default 0): ").strip()

    try:
        prices = [float(part.strip()) for part in raw_prices.split(",") if part.strip()]
        discount = float(raw_discount) if raw_discount else 0.0
        tax = float(raw_tax) if raw_tax else 0.0
        result = calculate_order_total(prices, discount, tax)
        print(
            f"\nItems: {result['item_count']} | Subtotal: ${result['subtotal']:.2f} | "
            f"Discount: -${result['discount_amount']:.2f} | "
            f"Tax: +${result['tax_amount']:.2f} | Final Total: ${result['final_total']:.2f}"
        )
    except (TypeError, ValueError) as err:
        print(f"Input Error: {err}")


if __name__ == "__main__":
    main()
