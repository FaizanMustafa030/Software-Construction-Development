"""Calculate totals, averages, and percentages."""

from collections.abc import Collection
from math import isclose, isfinite


def _is_finite_number(value):
    return type(value) is int or (type(value) is float and isfinite(value))


def calculate_total(marks):
    """Sum an iterable of finite integer or floating-point values."""
    return sum(marks)


def calculate_average(marks):
    """Return a mean within the range of a nonempty collection of finite numbers."""
    assert isinstance(marks, Collection) and len(marks) > 0, (
        "Average requires a nonempty collection."
    )
    assert all(_is_finite_number(mark) for mark in marks), "Average requires finite numbers."

    average = calculate_total(marks) / len(marks)
    lowest = min(marks)
    highest = max(marks)
    assert (
        (lowest <= average or isclose(lowest, average, abs_tol=1e-12))
        and (average <= highest or isclose(average, highest, abs_tol=1e-12))
    ), "Average must be within the range of the supplied values."
    return average


def calculate_percentage(total_marks, maximum_total_marks):
    """Return the ratio as a percentage, given a finite total and positive maximum."""
    assert _is_finite_number(total_marks), "Total must be a finite number."
    assert _is_finite_number(maximum_total_marks) and maximum_total_marks > 0, (
        "Maximum total must be a positive finite number."
    )
    return total_marks * 100 / maximum_total_marks
