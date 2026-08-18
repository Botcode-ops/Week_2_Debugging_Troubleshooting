# Week 2 – Debugging and Troubleshooting Python Applications

## Project Overview

This project demonstrates a debugging workflow using a Student Grade Calculator. The repository contains an intentionally buggy version, a corrected implementation, and documentation explaining the defects and fixes.

## Files

- `buggy_app.py` – intentionally buggy starting point
- `fixed_app.py` – corrected and refactored implementation
- `debugging_report.md` – bug analysis and resolution log
- `sample_marks.txt` – sample input for testing
- `README.md` – project instructions

## Requirements

Python 3.9 or newer. No third-party packages are required.

## Run the Buggy Version

```bash
python3 buggy_app.py
```

Enter:

```text
sample_marks.txt
```

The buggy version demonstrates the incorrect average behavior.

## Run the Fixed Version

```bash
python3 fixed_app.py
```

Enter:

```text
sample_marks.txt
```

Expected output is approximately:

```text
Marks: [80, 90, 70, 60, 100]
Average: 80.00
Grade: B
```

## Debugging Workflow

1. Review the original code.
2. Reproduce the incorrect behavior.
3. Identify the root cause.
4. Implement a focused fix.
5. Add validation and exception handling.
6. Refactor for readability.
7. Test normal and edge cases.

## Manual Test Cases

| Case | Input | Expected |
|---|---|---|
| Normal marks | 80,90,70,60,100 | Average 80, Grade B |
| Boundary | 0,100 | Average 50, Grade D |
| Invalid negative | -5 | Validation error |
| Invalid high mark | 101 | Validation error |
| Missing file | missing.txt | File-not-found error |
| Non-numeric line | abc | Line-specific validation error |
| Empty file | empty file | No valid marks error |

## Design Improvements

The corrected version uses small functions, explicit validation, `pathlib` for file paths, context-managed file I/O, meaningful error messages, and a clear separation between business logic and CLI handling.
