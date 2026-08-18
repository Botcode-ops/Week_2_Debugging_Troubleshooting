# Week 2 Debugging and Troubleshooting Report

## Project

Student Grade Calculator

## Objective

The purpose of this exercise is to identify, reproduce, fix, and document bugs in a Python application while improving code clarity and reliability.

## Bug 1 – Incorrect Average Calculation

### Original behavior

The original `calculate_average()` function initialized `total` correctly but then replaced the total with each mark:

```python
for mark in marks:
    total = mark
```

As a result, only the final mark was used in the average calculation.

### Fix

The corrected implementation uses:

```python
sum(marks) / len(marks)
```

and validates that the list is not empty.

## Bug 2 – Missing Input Validation

The original program accepted any integer as a mark. Values below 0 or above 100 could therefore be processed as valid marks.

### Fix

A `validate_mark()` function was added to enforce the range 0–100.

## Bug 3 – Empty Marks List

An empty list caused a division-by-zero error.

### Fix

The corrected `calculate_average()` function raises a clear `ValueError` when no marks are supplied.

## Bug 4 – File Errors

The original file-loading function did not provide application-level handling for a missing file.

### Fix

`load_marks()` checks for file existence and the main function handles `FileNotFoundError`.

## Bug 5 – Invalid File Contents

Non-numeric lines caused an unhandled `ValueError`.

### Fix

Each non-empty line is converted inside a `try/except` block. The error message includes the line number so the problem can be located quickly.

## Refactoring

The corrected program separates responsibilities into small functions:

- `validate_mark()`
- `calculate_average()`
- `get_grade()`
- `load_marks()`
- `main()`

This improves readability, testing, and maintainability.

## Validation Plan

The corrected program should be tested with:

1. Valid marks such as 80, 90, and 70.
2. A single mark.
3. Marks at boundaries 0 and 100.
4. Negative marks.
5. Marks greater than 100.
6. A missing file.
7. A file containing non-numeric data.
8. An empty file.

## Performance

The corrected average calculation uses `sum()` and a single validation pass, giving linear time complexity, O(n), for n marks. No numerical benchmark is claimed here because execution-time measurements depend on the local environment.

## Conclusion

The debugging exercise demonstrates how systematic inspection, controlled reproduction, input validation, exception handling, and modular refactoring improve Python application reliability without changing the intended purpose of the program.
