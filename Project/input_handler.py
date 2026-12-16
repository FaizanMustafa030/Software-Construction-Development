"""Read student details and subject marks from the terminal."""

from config import MAXIMUM_SUBJECT_MARKS, SUBJECTS
from validation import (
    normalize_student_id,
    validate_mark,
    validate_student_id,
    validate_student_name,
)

CANCEL_COMMAND = "/cancel"


def _is_cancelled(text):
    return text.strip().lower() == CANCEL_COMMAND


def get_student_details():
    """Retry invalid details and return None if the user cancels."""
    while True:
        student_name = input("Student name: ")
        if _is_cancelled(student_name):
            return None
        if validate_student_name(student_name):
            break
        print("Invalid name. Include a letter and use name punctuation such as hyphens or apostrophes.")

    while True:
        student_id = input("Student ID: ")
        if _is_cancelled(student_id):
            return None
        if validate_student_id(student_id):
            return student_name.strip(), normalize_student_id(student_id)
        print("Invalid student ID. Use ASCII letters, digits, and single internal hyphens.")


def get_marks():
    """Read valid marks in subject order, or return None on cancellation."""
    print(f"\nEnter marks out of {MAXIMUM_SUBJECT_MARKS} for each subject.")
    marks = []
    for subject in SUBJECTS:
        while True:
            mark_text = input(f"{subject}: ").strip()
            if _is_cancelled(mark_text):
                return None

            # Check the text before converting it, keeping the original decimal point.
            has_valid_number_format = mark_text.replace(".", "", 1).isdecimal()
            if not has_valid_number_format:
                print(
                    f"Invalid {subject} mark format. Enter an unsigned whole number or decimal."
                )
                continue

            try:
                mark = float(mark_text)
            except ValueError:
                print(f"Could not convert the {subject} mark. Enter a whole number or decimal.")
                continue

            if validate_mark(mark):
                marks.append(mark)
                break
            print(f"Invalid {subject} mark. Enter a mark from 0 to {MAXIMUM_SUBJECT_MARKS}.")
    return marks
