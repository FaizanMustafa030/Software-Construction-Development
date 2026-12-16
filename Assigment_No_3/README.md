# Assignment 3: Unit Testing with pytest

## Objective

Practice writing and running unit tests with pytest by testing a small Python
function that uses the standard library's square-root implementation.

## Selected function

The `square_root` function in `square_root.py` calls `math.sqrt()` (imported
directly from Python's `math` module). It does not reimplement the square-root
calculation. The function returns the square root for a valid non-negative
number; `math.sqrt()` raises the appropriate exception for invalid inputs.

## Install pytest

From the project directory, install pytest with:

```powershell
python -m pip install pytest
```

## Test cases

The six tests in `test_square_root.py` check:

1. **Positive perfect square (25):** returns 5.0.
2. **Positive non-perfect square (2):** returns approximately 1.41421356237.
3. **Zero boundary value:** returns 0.0.
4. **Fractional input (0.25):** returns 0.5.
5. **Negative input (-1):** raises `ValueError`.
6. **Invalid string input ("four"):** raises `TypeError`.

The numerical results use `pytest.approx()` for floating-point comparisons.
The exception cases use `pytest.raises()` to verify the expected errors.

## Run the tests

Run all tests with verbose output from the project directory:

```powershell
python -m pytest -v
```

## Test execution results

Command run in the VS Code terminal:

```powershell
python -m pytest -v
```

Result: **6 passed in 0.06s** (Python 3.14.4, pytest 9.2.0). All six test
cases passed.

## Conclusion

The tests cover expected numeric results, a boundary value, and invalid inputs.
They demonstrate that the function delegates square-root behavior to
Python's standard library and that pytest can verify both return values and
exceptions.
