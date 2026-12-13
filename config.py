"""Shared subjects, mark limits, and provisional grading scale."""

SUBJECTS = ("Python", "Database", "Software Engineering")
MAXIMUM_SUBJECT_MARKS = 100
MAXIMUM_TOTAL_MARKS = MAXIMUM_SUBJECT_MARKS * len(SUBJECTS)
# Provisional project policy. Each subject must meet this mark to pass.
PASS_MARK = 50

# Minimum percentage, letter grade, and GPA, ordered from highest to lowest.
GRADING_SCALE = (
    (85, "A", 4.00),
    (80, "A-", 3.67),
    (75, "B+", 3.33),
    (70, "B", 3.00),
    (65, "B-", 2.67),
    (60, "C+", 2.33),
    (55, "C", 2.00),
    (50, "D", 1.00),
    (None, "F", 0.00),  # Applies when no earlier threshold is met.
)
