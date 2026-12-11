# AI Test Review & Edge-Case Expansion (`AI_TEST_REVIEW.md`)

This document reviews every initial AI-generated unit test in `TestCalculateOrderTotalAI` ([test_main.py](test_main.py)), identifies edge cases missed by the AI, and documents the additional tests added in `TestCalculateOrderTotalEdgeCases`.

---

## Review of Initial AI-Generated Tests

### 1. `test_valid_order_with_discount_and_tax`
1. **What the test checks:** Verifies `calculate_order_total([25.0, 15.5, 9.5], discount_percent=10, tax_percent=8)` returns exact `item_count`, `subtotal`, `discount_amount`, `tax_amount`, and `final_total`.
2. **Why the test is important:** Confirms the main calculation pipeline and verifies that tax (`$3.60`) is computed *after* subtracting the discount (`$50.00 - $5.00 = $45.00`), not before.
3. **Whether the AI test is correct:** Yes — verified mathematically and executed cleanly.
4. **What edge cases the AI missed:** Did not check binary floating-point rounding traps like `0.1 + 0.2` (`0.30000000000000004`), nor `tuple` input containers.
5. **What additional test I added:** `test_floating_point_precision_rounds_to_two_decimals` and `test_tuple_of_prices_is_supported`.
6. **Why the additional test improves coverage:** Proves `round(..., 2)` prevents floating-point drift on decimal prices and ensures tuple sequences work identically to lists.

### 2. `test_default_discount_and_tax_are_zero`
1. **What the test checks:** Calls `calculate_order_total([10.0, 20.0])` without optional parameters and checks that discount and tax default to `0.0`.
2. **Why the test is important:** Confirms default argument values work as expected for callers who only pass prices.
3. **Whether the AI test is correct:** Yes.
4. **What edge cases the AI missed:** Did not test a free `$0.00` promotional item (`[0.0, 20.0]`), which is the exact lower boundary for valid prices (`>= 0`).
5. **What additional test I added:** `test_zero_price_free_item_is_allowed`.
6. **Why the additional test improves coverage:** Catches off-by-one comparison bugs such as `price <= 0` instead of `price < 0`.

### 3. `test_full_hundred_percent_discount`
1. **What the test checks:** Verifies the upper boundary `discount_percent=100` reduces `final_total` and `tax_amount` to `0.0`.
2. **Why the test is important:** Catches boundary errors like `discount >= 100` instead of `discount > 100`.
3. **Whether the AI test is correct:** Yes.
4. **What edge cases the AI missed:** Tested `discount_percent=100`, but never tested the matching `tax_percent=100` upper boundary or any invalid `tax_percent` range (`< 0` or `> 100`).
5. **What additional test I added:** `test_tax_boundary_and_invalid_tax_range`.
6. **Why the additional test improves coverage:** Closes the entire `tax_percent` validation gap (`0 <= tax_percent <= 100`).

### 4. `test_empty_prices_raises_value_error`
1. **What the test checks:** Ensures passing `[]` raises `ValueError`.
2. **Why the test is important:** Prevents an empty cart from silently returning `$0.00` totals.
3. **Whether the AI test is correct:** Yes.
4. **What edge cases the AI missed:** Did not check non-list/non-tuple container inputs such as a string `"123"`, `None`, an integer `100`, or a `set`.
5. **What additional test I added:** `test_invalid_prices_container_types_raise_type_error`.
6. **Why the additional test improves coverage:** Specifically catches `str` inputs (which have `len("123") == 3` and can iterate like a list if container type checking is missing).

### 5. `test_negative_price_raises_value_error`
1. **What the test checks:** Ensures `[10.0, -5.0]` raises `ValueError`.
2. **Why the test is important:** Prevents negative prices from lowering the order total unfairly.
3. **Whether the AI test is correct:** Yes.
4. **What edge cases the AI missed:** Missed `float("nan")`, `float("inf")`, and `float("-inf")` — where `float("nan") < 0` evaluates to `False` in Python and would bypass a naive `< 0` check!
5. **What additional test I added:** `test_non_finite_floats_raise_value_error`.
6. **Why the additional test improves coverage:** Verifies `math.isfinite()` enforcement across `prices`, `discount_percent`, and `tax_percent`.

### 6. `test_invalid_discount_range_raises_value_error`
1. **What the test checks:** Ensures `discount_percent=-1` and `discount_percent=105` raise `ValueError`.
2. **Why the test is important:** Protects against invalid negative discounts or >100% discounts.
3. **Whether the AI test is correct:** Yes.
4. **What edge cases the AI missed:** Only checked integers far from `0` and `100` (`-1`, `105`), and missed `tax_percent` invalid bounds (`-0.01`, `100.01`).
5. **What additional test I added:** `test_tax_boundary_and_invalid_tax_range` (using tight boundaries `-0.01` and `100.01`).
6. **Why the additional test improves coverage:** Catches off-by-one boundary defects near `0` and `100`.

### 7. `test_non_numeric_price_raises_type_error`
1. **What the test checks:** Ensures `["10.00"]` raises `TypeError`.
2. **Why the test is important:** Ensures string prices are rejected explicitly rather than failing silently or concatenating.
3. **Whether the AI test is correct:** Yes.
4. **What edge cases the AI missed:** Missed Python's classic `bool` trap! Because `bool` is a subclass of `int` (`isinstance(True, (int, float))` is `True`), passing `True` or `False` succeeds unless explicitly rejected.
5. **What additional test I added:** `test_boolean_inputs_raise_type_error`.
6. **Why the additional test improves coverage:** Ensures `True` and `False` raise `TypeError` whether passed in `prices`, `discount_percent`, or `tax_percent`.
