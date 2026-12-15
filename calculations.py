"""Calculate totals, averages, and percentages."""

from collections.abc import Collection, Iterable
from math import isclose, isfinite


def _require_finite_number(value, label):
    if type(value) not in (int, float):
        raise TypeError(f"{label} must be an integer or float.")
    if type(value) is float and not isfinite(value):
        raise ValueError(f"{label} must be finite.")
    return value


def calculate_total(marks):
    """Sum an iterable of finite integer or floating-point values."""
    if not isinstance(marks, Iterable) or isinstance(marks, (str, bytes, bytearray)):
        raise TypeError("Total requires an iterable of numbers.")
    total = sum(_require_finite_number(mark, "Each value") for mark in marks)
    return _require_finite_number(total, "Calculated total")


def calculate_average(marks):
    """Return a mean within the range of a nonempty collection of finite numbers."""
    if not isinstance(marks, Collection) or isinstance(marks, (str, bytes, bytearray)):
        raise TypeError("Average requires a collection of numbers.")
    if not marks:
        raise ValueError("Average requires at least one value.")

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
    _require_finite_number(total_marks, "Total")
    _require_finite_number(maximum_total_marks, "Maximum total")
    if maximum_total_marks <= 0:
        raise ValueError("Maximum total must be greater than zero.")

    percentage = total_marks * 100 / maximum_total_marks
    return _require_finite_number(percentage, "Calculated percentage")
