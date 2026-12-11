# Mutation Testing Report (`MUTATION_TEST_REPORT.md`)

This report documents controlled, reversible mutation testing performed on `calculate_order_total` and `_validate_numeric` in [main.py](main.py) to verify that the unit test suite in [test_main.py](test_main.py) actually catches bugs when the code breaks.

---

## Baseline (Before Mutations)

- **Command:** `python -m unittest test_main.py -v`
- **Result:** `Ran 14 tests in 0.002s — OK` (14 passed, 0 failed)

---

## Mutation 1: Changing a Comparison Operator (`price < 0` → `price <= 0`)

- **Original Function Behavior:** Allows free `$0.00` promotional items (`price >= 0`) and rejects strictly negative prices (`price < 0`).
- **Intentional Bug Introduced:** Changed `if price < 0:` to `if price <= 0:` in `calculate_order_total` (`main.py` line 38).
- **Test That Detected the Bug:** `TestCalculateOrderTotalEdgeCases.test_zero_price_free_item_is_allowed` *(an edge-case test added during our review that the initial AI tests had missed)*.
- **Actual Failure Output:**
  ```text
  ERROR: test_zero_price_free_item_is_allowed (test_main.TestCalculateOrderTotalEdgeCases.test_zero_price_free_item_is_allowed)
  ----------------------------------------------------------------------
  Traceback (most recent call last):
    File "test_main.py", line 60, in test_zero_price_free_item_is_allowed
      result = calculate_order_total([0.0, 20.0], discount_percent=10, tax_percent=5)
    File "main.py", line 39, in calculate_order_total
      raise ValueError(f"prices[{index}] cannot be negative.")
  ValueError: prices[0] cannot be negative.
  ----------------------------------------------------------------------
  Ran 14 tests in 0.003s
  FAILED (errors=1)
  ```
- **Fix Applied:** Restored `if price < 0:` (`git checkout -- main.py`).

---

## Mutation 2: Removing an Input Validation Condition (`bool` Check Removed)

- **Original Function Behavior:** Explicitly rejects `bool` values (`True`, `False`) with a `TypeError` because in Python `bool` is a subclass of `int`.
- **Intentional Bug Introduced:** Removed `isinstance(value, bool) or ` from `_validate_numeric` in `main.py` line 9 (`if not isinstance(value, (int, float)):`).
- **Test That Detected the Bug:** `TestCalculateOrderTotalEdgeCases.test_boolean_inputs_raise_type_error` *(another missed edge case added during review)*.
- **Actual Failure Output:**
  ```text
  FAIL: test_boolean_inputs_raise_type_error (test_main.TestCalculateOrderTotalEdgeCases.test_boolean_inputs_raise_type_error)
  ----------------------------------------------------------------------
  Traceback (most recent call last):
    File "test_main.py", line 68, in test_boolean_inputs_raise_type_error
      with self.assertRaises(TypeError):
  AssertionError: TypeError not raised
  ----------------------------------------------------------------------
  Ran 14 tests in 0.003s
  FAILED (failures=1)
  ```
- **Fix Applied:** Restored `if isinstance(value, bool) or not isinstance(value, (int, float)):` (`git checkout -- main.py`).

---

## Mutation 3: Changing a Return Calculation (Tax Computed Before Discount)

- **Original Function Behavior:** Computes tax on `discounted_subtotal` (`subtotal - discount_amount`).
- **Intentional Bug Introduced:** Changed `tax_amount = discounted_subtotal * (tax / 100.0)` to `tax_amount = subtotal * (tax / 100.0)` in `main.py` line 53.
- **Tests That Detected the Bug (3 failures):**
  - `TestCalculateOrderTotalAI.test_full_hundred_percent_discount`
  - `TestCalculateOrderTotalAI.test_valid_order_with_discount_and_tax`
  - `TestCalculateOrderTotalEdgeCases.test_zero_price_free_item_is_allowed`
- **Actual Failure Output (excerpt):**
  ```text
  FAIL: test_full_hundred_percent_discount (test_main.TestCalculateOrderTotalAI.test_full_hundred_percent_discount)
  AssertionError: 5.0 != 0.0

  FAIL: test_valid_order_with_discount_and_tax (test_main.TestCalculateOrderTotalAI.test_valid_order_with_discount_and_tax)
  AssertionError: {'discount_amount': 5.0, 'tax_amount': 4.0, 'final_total': 49.0, ...}
               != {'discount_amount': 5.0, 'tax_amount': 3.6, 'final_total': 48.6, ...}

  FAIL: test_zero_price_free_item_is_allowed (test_main.TestCalculateOrderTotalEdgeCases.test_zero_price_free_item_is_allowed)
  AssertionError: 1.0 != 0.9
  ----------------------------------------------------------------------
  Ran 14 tests in 0.004s
  FAILED (failures=3)
  ```
- **Fix Applied:** Restored `tax_amount = discounted_subtotal * (tax / 100.0)` (`git checkout -- main.py`).

---

## Mutation 4: Mishandling an Empty Input (`len(prices) == 0` Check Removed)

- **Original Function Behavior:** Raises `ValueError("prices cannot be empty.")` when an empty list or tuple is passed.
- **Intentional Bug Introduced:** Removed the `if len(prices) == 0:` validation block in `main.py`.
- **Test That Detected the Bug:** `TestCalculateOrderTotalAI.test_empty_prices_raises_value_error`.
- **Actual Failure Output:**
  ```text
  FAIL: test_empty_prices_raises_value_error (test_main.TestCalculateOrderTotalAI.test_empty_prices_raises_value_error)
  ----------------------------------------------------------------------
  Traceback (most recent call last):
    File "test_main.py", line 38, in test_empty_prices_raises_value_error
      with self.assertRaises(ValueError):
  AssertionError: ValueError not raised
  ----------------------------------------------------------------------
  Ran 14 tests in 0.002s
  FAILED (failures=1)
  ```
- **Fix Applied:** Restored the empty-input validation check (`git checkout -- main.py`).

---

## Final Test Results After Restoration

- **Verification Command:** `git diff main.py` (no differences; original code completely restored)
- **Test Execution Command:** `python -m unittest test_main.py -v`
- **Final Result:** **14 tests ran in 0.002s — ALL 14 PASSED (`OK`, 0 failures, 0 errors)**.
