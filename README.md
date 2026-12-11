# Task 5 – Tests First With AI (`Order Total Calculator`)

**AI-Assisted Test-Driven Development, Edge-Case Review & Controlled Mutation Testing**

---

## Internship Task Description

> *"Ask AI to write unit tests for a function you wrote. Review them, add the edge cases it missed, and make sure every test fails when you break the function on purpose."*

---

## Project Overview

This beginner-friendly Python project implements an **Order Total Calculator** (`main.py`) and pairs it with a thoroughly reviewed `unittest` suite (`test_main.py`). Instead of accepting AI-generated unit tests blindly, every AI test was reviewed in [AI_TEST_REVIEW.md](AI_TEST_REVIEW.md), expanded with missed Python edge cases, and proven effective via 4 reversible mutations documented in [MUTATION_TEST_REPORT.md](MUTATION_TEST_REPORT.md).

---

## Function Description

### Core Function: `calculate_order_total(prices, discount_percent=0.0, tax_percent=0.0)`
- **Purpose:** Calculates an order's `item_count`, `subtotal`, `discount_amount`, `tax_amount`, and `final_total` from item prices, a discount percentage, and a tax percentage.
- **Why Selected:** Shopping-cart pricing is easy for beginners to understand, has clear mathematical business rules (tax applies *after* discounting), and contains rich validation and boundary conditions (`0.00` free items, `0%`–`100%` bounds, boolean traps, and `NaN`/`inf` floats) that make unit testing and mutation testing genuinely meaningful.
- **Validation Rules (using `_validate_numeric`):**
  - `prices` must be a non-empty `list` or `tuple` of finite numbers `>= 0`.
  - `discount_percent` and `tax_percent` must be finite numbers between `0` and `100` inclusive.
  - Booleans (`True`/`False`), strings, `None`, `NaN`, and `inf` are explicitly rejected with `TypeError` or `ValueError`.

---

## Project Structure

```text
Task5-Tests-First-With-AI/
├── .gitignore                 # Excludes Python cache, .env secrets, and editor artifacts
├── AI_TEST_REVIEW.md          # Line-by-test review of AI tests and added edge cases
├── MUTATION_TEST_REPORT.md    # 4 controlled reversible mutations and exact test failures
├── README.md                  # Full Task 5 documentation and results
├── main.py                    # Original calculate_order_total function and CLI
└── test_main.py               # 14 unit tests (7 AI-generated + 7 review edge-case tests)
```

---

## AI-Generated Unit Testing Approach

In `test_main.py`, the first test class (`TestCalculateOrderTotalAI`) contains **7 AI-generated tests** covering:
- Standard order calculation with discount and tax
- Default `0.0` discount and tax arguments
- `100%` full-discount boundary
- Empty list `[]` (`ValueError`)
- Negative price (`ValueError`)
- Out-of-range discount (`< 0` or `> 100`)
- Non-numeric string price (`TypeError`)

---

## Test Review & Additional Edge Cases

During the review documented in [AI_TEST_REVIEW.md](AI_TEST_REVIEW.md), **7 critical edge-case gaps** were discovered and added to `TestCalculateOrderTotalEdgeCases`:
1. **Free `$0.00` item boundary** (`test_zero_price_free_item_is_allowed`) — catches `price <= 0` off-by-one bugs.
2. **Boolean type trap** (`test_boolean_inputs_raise_type_error`) — catches `True`/`False` bypassing `isinstance(..., (int, float))`.
3. **Non-finite floats** (`test_non_finite_floats_raise_value_error`) — rejects `NaN`, `inf`, and `-inf`.
4. **Invalid container types** (`test_invalid_prices_container_types_raise_type_error`) — rejects `"123"`, `None`, `100`, and `set`.
5. **Tuple container support** (`test_tuple_of_prices_is_supported`) — verifies tuples work identically to lists.
6. **`tax_percent` bounds** (`test_tax_boundary_and_invalid_tax_range`) — verifies `100%` tax and rejects `-0.01` and `100.01`.
7. **Floating-point rounding** (`test_floating_point_precision_rounds_to_two_decimals`) — verifies `[0.1, 0.2]` rounds cleanly to `0.3`.

---

## Mutation Testing Explanation

To prove the test suite actually catches bugs, **4 controlled, reversible mutations** were introduced one by one into `main.py` and documented in [MUTATION_TEST_REPORT.md](MUTATION_TEST_REPORT.md):

| Mutation | Bug Introduced | Detecting Test(s) |
| --- | --- | --- |
| 1. Comparison operator | `price < 0` → `price <= 0` | `test_zero_price_free_item_is_allowed` (1 error) |
| 2. Removed validation | Removed `isinstance(value, bool)` check | `test_boolean_inputs_raise_type_error` (1 failure) |
| 3. Calculation logic | Tax applied to `subtotal` instead of `discounted_subtotal` | 3 failures (`test_full_hundred_percent_discount`, `test_valid_order_with_discount_and_tax`, `test_zero_price_free_item_is_allowed`) |
| 4. Empty input handling | Removed `len(prices) == 0` check | `test_empty_prices_raises_value_error` (1 failure) |

Notably, **Mutations 1 and 2 were only caught by the edge-case tests added during human review**—proving why reviewing AI tests is essential. After each mutation, `main.py` was restored cleanly (`git diff main.py` empty) and all **14 tests passed**.

---

## Installation Instructions

No external packages or API keys are required. Only Python 3 (tested with **Python 3.14.3**) and its standard library are needed.

```bash
cd Task5-Tests-First-With-AI
python --version
```

*(Security note: Because this project runs offline with no external APIs, no API keys are used or stored; `.env` and `.env.*` remain safely listed in `.gitignore`.)*

---

## How to Execute the Program

### Quick Demo Mode
```bash
python main.py --demo
```

### Example Input and Output (`--demo`)
```text
=== Order Total Calculator Demo ===
Item Prices     : [25.0, 15.5, 9.5]
Item Count      : 3
Subtotal        : $50.00
Discount (10%)  : -$5.00
Tax (8%)        : +$3.60
Final Total     : $48.60
```

### Interactive CLI Mode
```bash
python main.py
```

---

## How to Run Tests

Run all 14 unit tests using Python's built-in `unittest` module:

```bash
python -m unittest test_main.py -v
```

**Observed Output:** `Ran 14 tests in 0.002s — OK` (14 passed, 0 failed).  
Using Python's standard-library `trace` module, every executable line inside `_validate_numeric` (lines 9–15) and `calculate_order_total` (lines 30–61) was executed during the test run.

---

## What I Learned

1. **AI tests are a strong starting point, not the finish line:** AI covered standard happy paths well, but missed subtle Python edge cases (`bool` being an `int` subclass, `NaN`/`inf` comparisons, and `$0.00` boundaries).
2. **Mutation testing proves test quality:** Breaking code on purpose immediately reveals which lines and edge cases are truly protected by tests and which ones would silently fail.
3. **Always restore and re-verify:** Every test run, mutation, and restoration step must be executed and verified—never assumed.
