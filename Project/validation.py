"""Validate student details and marks at the application boundary."""

from unicodedata import category

from config import MAXIMUM_SUBJECT_MARKS, SUBJECTS


def validate_student_name(name):
    """Accept names with letters, combining marks, spaces, and name punctuation."""
    if not isinstance(name, str) or not name.strip():
        return False

    has_letter = False
    for character in name:
        if character.isalpha():
            has_letter = True
        elif not (
            category(character) in ("Mn", "Mc", "Me", "Zs") or character in "-'’.‐‑·"
        ):
            return False

    return has_letter


def validate_student_id(student_id):
    """Accept ASCII alphanumeric groups separated by single internal hyphens."""
    if not isinstance(student_id, str):
        return False

    student_id = student_id.strip()
    return student_id.isascii() and all(part.isalnum() for part in student_id.split("-"))


def normalize_student_id(student_id):
    """Return the canonical form of a validated student ID."""
    return student_id.strip().upper()


def validate_mark(mark):
    """Check that one mark is a number from zero through the subject maximum."""
    # Checking exact types excludes bool, which is a subclass of int.
    if type(mark) not in (int, float):
        return False

    return 0 <= mark <= MAXIMUM_SUBJECT_MARKS


def validate_marks(marks):
    """Check that a list or tuple contains one valid mark per subject."""
    if not isinstance(marks, (list, tuple)):
        return False
    if len(marks) != len(SUBJECTS):
        return False

    return all(validate_mark(mark) for mark in marks)
