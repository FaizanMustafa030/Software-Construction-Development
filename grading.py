"""Map overall percentages to letter grades and GPA."""

from config import GRADING_SCALE


def _lookup_grade_and_gpa(percentage):
    """Return the grade and GPA from the first matching row in the scale."""
    for minimum_percentage, grade, gpa in GRADING_SCALE:
        if minimum_percentage is None or percentage >= minimum_percentage:
            return grade, gpa


def calculate_grade(percentage):
    grade, _ = _lookup_grade_and_gpa(percentage)
    return grade


def calculate_gpa(percentage):
    _, gpa = _lookup_grade_and_gpa(percentage)
    return gpa
