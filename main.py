# Student Performance Analyzer
# Week 3 (v0.3)

SUBJECTS = ("Python", "Database", "Software Engineering")
MAXIMUM_SUBJECT_MARKS = 100
MAXIMUM_TOTAL_MARKS = MAXIMUM_SUBJECT_MARKS * len(SUBJECTS)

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


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    """Return the mean of a nonempty list of marks."""
    return calculate_total(marks) / len(marks)


def calculate_percentage(total_marks, maximum_total_marks):
    return total_marks * 100 / maximum_total_marks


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
