"""Validate the count, numeric type, and range of subject marks."""

from config import MAXIMUM_SUBJECT_MARKS, SUBJECTS


def validate_marks(marks):
    """Check that each subject has a numeric mark in the allowed range."""
    if len(marks) != len(SUBJECTS):
        return False

    for mark in marks:
        is_numeric = type(mark) in (int, float)
        if not is_numeric:
            return False

        is_within_range = 0 <= mark <= MAXIMUM_SUBJECT_MARKS
        if not is_within_range:
            return False

    return True
