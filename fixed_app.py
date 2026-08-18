"""
Week 2 Debugging Exercise - Fixed Student Grade Calculator

The program reads marks from a text file, validates them, calculates
the average, and assigns a grade.
"""

from __future__ import annotations

from pathlib import Path


def validate_mark(mark: int) -> int:
    """Validate that a mark is an integer between 0 and 100."""
    if not 0 <= mark <= 100:
        raise ValueError(f"Mark must be between 0 and 100: {mark}")
    return mark


def calculate_average(marks: list[int]) -> float:
    """Return the arithmetic mean of a non-empty list of valid marks."""
    if not marks:
        raise ValueError("At least one mark is required.")
    validated_marks = [validate_mark(mark) for mark in marks]
    return sum(validated_marks) / len(validated_marks)


def get_grade(average: float) -> str:
    """Return a letter grade based on the average score."""
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")

    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 40:
        return "D"
    return "F"


def load_marks(filename: str | Path) -> list[int]:
    """Load and validate one integer mark per non-empty line."""
    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError(f"Marks file not found: {path}")

    marks: list[int] = []

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            value = line.strip()

            if not value:
                continue

            try:
                mark = int(value)
            except ValueError as exc:
                raise ValueError(
                    f"Invalid mark on line {line_number}: {value!r}"
                ) from exc

            marks.append(validate_mark(mark))

    if not marks:
        raise ValueError("The marks file contains no valid marks.")

    return marks


def main() -> None:
    """Run the command-line application."""
    filename = input("Enter marks file: ").strip()

    try:
        marks = load_marks(filename)
        average = calculate_average(marks)

        print("Marks:", marks)
        print(f"Average: {average:.2f}")
        print("Grade:", get_grade(average))

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
