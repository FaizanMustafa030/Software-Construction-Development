"""Map overall percentages to letter grades and GPA."""

from config import GRADING_SCALE


def _lookup_grade_and_gpa(percentage):
    """Return the grade and GPA from the first matching row in the scale."""
    if type(percentage) not in (int, float):
        raise TypeError("Percentage must be an integer or float.")
    if not 0 <= percentage <= 100:
        raise ValueError("Percentage must be finite and between 0 and 100.")
    for minimum_percentage, grade, gpa in GRADING_SCALE:
        if minimum_percentage is None or percentage >= minimum_percentage:
            return grade, gpa


def calculate_grade(percentage):
    """Return the grade for a numeric percentage from 0 to 100 inclusive."""
    grade, _ = _lookup_grade_and_gpa(percentage)
    return grade


def calculate_gpa(percentage):
    """Return the GPA for a numeric percentage from 0 to 100 inclusive."""
    _, gpa = _lookup_grade_and_gpa(percentage)
    return gpa
