"""Format and print a student's calculated result."""

from config import MAXIMUM_SUBJECT_MARKS, MAXIMUM_TOTAL_MARKS, SUBJECTS


def display_result(
    student_details,
    marks,
    total_marks,
    average_marks,
    percentage,
    grade,
    gpa,
):
    student_name, student_id = student_details
    print("\nStudent Result")
    print("-" * 36)
    print(f"Name: {student_name}")
    print(f"Student ID: {student_id}")
    print()

    for subject, mark in zip(SUBJECTS, marks):
        print(f"{subject}: {mark:.2f} / {MAXIMUM_SUBJECT_MARKS}")

    print("-" * 36)
    print(f"Total marks: {total_marks:.2f} / {MAXIMUM_TOTAL_MARKS}")
    print(f"Average marks: {average_marks:.2f} / {MAXIMUM_SUBJECT_MARKS}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print(f"GPA: {gpa:.2f}")
