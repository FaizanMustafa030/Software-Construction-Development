"""Unit tests for the square_root function."""

import pytest

from square_root import square_root


def test_positive_perfect_square():
    assert square_root(25) == pytest.approx(5.0)


def test_positive_non_perfect_square():
    assert square_root(2) == pytest.approx(1.41421356237)


def test_zero_boundary_value():
    assert square_root(0) == pytest.approx(0.0)


def test_fractional_input():
    assert square_root(0.25) == pytest.approx(0.5)


def test_negative_input_raises_value_error():
    with pytest.raises(ValueError):
        square_root(-1)


def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        square_root("four")
