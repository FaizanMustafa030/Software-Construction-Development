"""Read student details and subject marks from the terminal."""

from config import MAXIMUM_SUBJECT_MARKS, SUBJECTS


def get_student_details():
    """Read the student's name and ID as text."""
    student_name = input("Student name: ").strip()
    student_id = input("Student ID: ").strip()
    return student_name, student_id


def get_marks():
    """Read marks in subject order and store None for malformed entries."""
    print(f"\nEnter marks out of {MAXIMUM_SUBJECT_MARKS} for each subject.")
    marks = []
    for subject in SUBJECTS:
        mark_text = input(f"{subject}: ").strip()
        # Ignore one decimal point for the format check and keep it for conversion.
        has_valid_number_format = mark_text.replace(".", "", 1).isdecimal()
        if has_valid_number_format:
            marks.append(float(mark_text))
        else:
            marks.append(None)
    return marks
