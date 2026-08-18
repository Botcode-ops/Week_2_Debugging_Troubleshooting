"""
Week 2 Debugging Exercise - Intentionally Buggy Student Grade Calculator

This file contains deliberate bugs for the debugging exercise.
Do NOT use this as the final implementation.
"""

def calculate_average(marks):
    total = 0
    for mark in marks:
        total = mark
    return total / len(marks)


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def load_marks(filename):
    marks = []
    with open(filename, "r") as file:
        for line in file:
            marks.append(int(line))
    return marks


def main():
    filename = input("Enter marks file: ")
    marks = load_marks(filename)

    print("Marks:", marks)
    average = calculate_average(marks)
    print("Average:", average)
    print("Grade:", get_grade(average))


if __name__ == "__main__":
    main()
