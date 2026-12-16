"""Analyze the overall percentages of students in a session."""

from calculations import calculate_average


def calculate_class_average(students):
    if not students:
        return None

    percentages = [student.calculate_percentage() for student in students]
    return calculate_average(percentages)


def find_highest_performing_students(students):
    if not students:
        return []

    percentages = [student.calculate_percentage() for student in students]
    highest_percentage = max(percentages)
    return [
        student for student, percentage in zip(students, percentages)
        if percentage == highest_percentage
    ]


def find_lowest_performing_students(students):
    if not students:
        return []

    percentages = [student.calculate_percentage() for student in students]
    lowest_percentage = min(percentages)
    return [
        student for student, percentage in zip(students, percentages)
        if percentage == lowest_percentage
    ]


def rank_students(students):
    """Return (rank, student) pairs using competition ranks for ties."""
    results = [(student.calculate_percentage(), student) for student in students]
    results.sort(key=lambda result: result[0], reverse=True)
    rankings = []
    previous_percentage = None
    rank = 0

    for position, (percentage, student) in enumerate(results, start=1):
        if percentage != previous_percentage:
            rank = position
            previous_percentage = percentage
        rankings.append((rank, student))

    return rankings


def compare_students(first_student, second_student):
    """Return both percentages, the gap in points, and the leader or None."""
    first_percentage = first_student.calculate_percentage()
    second_percentage = second_student.calculate_percentage()
    gap = abs(first_percentage - second_percentage)

    higher_performer = None
    if first_percentage > second_percentage:
        higher_performer = first_student
    elif second_percentage > first_percentage:
        higher_performer = second_student

    return first_percentage, second_percentage, gap, higher_performer


def compare_student_with_class(student, students):
    """Return the student's percentage, class average, and signed difference."""
    student_percentage = student.calculate_percentage()
    class_average = calculate_class_average(students)
    if class_average is None:
        return student_percentage, None, None

    difference = student_percentage - class_average
    return student_percentage, class_average, difference
