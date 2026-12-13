"""Calculate totals, averages, and percentages."""


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    """Return the mean of a nonempty list of marks."""
    return calculate_total(marks) / len(marks)


def calculate_percentage(total_marks, maximum_total_marks):
    return total_marks * 100 / maximum_total_marks
