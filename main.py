"""Coordinate the Student Performance Analyzer terminal application."""

# Week 4 (v0.4)

from calculations import calculate_average, calculate_percentage, calculate_total
from config import MAXIMUM_SUBJECT_MARKS, MAXIMUM_TOTAL_MARKS
from grading import calculate_gpa, calculate_grade
from input_handler import get_marks, get_student_details
from reports import display_result
from validation import validate_marks


def main():
    """Collect input, validate marks, and show the result."""
    print("=" * 36)
    print("Student Performance Analyzer")
    print("=" * 36)

    student_details = get_student_details()
    marks = get_marks()
    if not validate_marks(marks):
        print(
            f"\nInvalid marks. Enter a number from 0 to {MAXIMUM_SUBJECT_MARKS} "
            "for each subject."
        )
        return

    total_marks = calculate_total(marks)
    average_marks = calculate_average(marks)
    percentage = calculate_percentage(total_marks, MAXIMUM_TOTAL_MARKS)
    grade = calculate_grade(percentage)
    gpa = calculate_gpa(percentage)
    display_result(
        student_details,
        marks,
        total_marks,
        average_marks,
        percentage,
        grade,
        gpa,
    )


if __name__ == "__main__":
    main()
