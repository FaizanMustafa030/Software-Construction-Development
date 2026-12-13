# Student Performance Analyzer

Student Performance Analyzer is a Python terminal application that calculates and displays a student's results in three subjects. The project grows incrementally with the weekly lectures.

## Course information

- **Course** — Software Construction and Development
- **University** — Superior University Gold Campus
- **Instructor** — Mr. Muhammad Qasim
- **Current version** — Week 4 (v0.4)
- **Week 4 topic** — Modularity and Separation of Concerns
- **Reference** — *Code Complete*, 2nd Edition, Chapter 5, “Design in Construction”

## Group members

| Member | Student ID | Assigned role |
| --- | --- | --- |
| Faizan | SU92-BSSEM-S24-030 | Development and Code Structure |
| Moiz | SU92-BSSEM-S24-025 | Development and Code Quality |

## Current features

- Displays the application heading and prompts for the student's name and ID.
- Accepts marks from 0 to 100 for Python, Database, and Software Engineering.
- Displays an invalid marks message when an entry is out of range or has an invalid format.
- Shows each subject mark, the total out of 300, the average, and the percentage.
- Adds a letter grade and GPA based on the overall percentage. Numeric results are displayed to two decimal places.

## Week 2 software construction concepts

Week 2 covered Writing Good Functions and used *Code Complete*, 2nd Edition, Chapter 7, “High-Quality Routines”.

- Each function has one primary responsibility and uses clear names for its inputs and return values.
- Calculation functions receive explicit inputs and return values. Terminal input and output happen in separate functions.
- A list stores marks in subject order. Both grade and GPA use one shared grading scale.
- `main()` coordinates the workflow. The main entry-point guard allows the functions to be imported without prompting for input.

## Week 3 software construction concepts

Week 3 covered Writing Understandable Code and used *Code Complete*, 2nd Edition, Chapter 19, “General Control Issues”.

- `validate_marks()` uses named Boolean values and separate guard clauses for numeric type and range. The type guard returns before a malformed value can reach the numeric comparison. The mark-count guard also returns early.
- `get_marks()` names the format check and explains why it ignores one decimal point while checking the text. Conversion still uses the original mark text.
- `_lookup_grade_and_gpa()` uses short-circuit evaluation. The `None` fallback row matches before Python attempts a numeric comparison.
- `main()` returns after printing the invalid-marks message. The successful path runs without another level of indentation. The result call and its parameter list put one value per line, and blank lines in `display_result()` make the output sections easier to find in the source.
- The refactoring preserves accepted input, validation, the grading table, and the exact terminal messages and formatting.

### Before and after

Week 2 combined the numeric-type and range checks in one expression.

```python
    for mark in marks:
        if type(mark) not in (int, float) or not 0 <= mark <= MAXIMUM_SUBJECT_MARKS:
            return False
```

Week 3 gives each check its own name and guard clause.

```python
    for mark in marks:
        is_numeric = type(mark) in (int, float)
        if not is_numeric:
            return False

        is_within_range = 0 <= mark <= MAXIMUM_SUBJECT_MARKS
        if not is_within_range:
            return False
```

Week 2 checked the mark text directly in the condition.

```python
        if mark_text.replace(".", "", 1).isdecimal():
            marks.append(float(mark_text))
```

Week 3 names the format check and explains the use of the decimal point.

```python
        # Ignore one decimal point for the format check and keep it for conversion.
        has_valid_number_format = mark_text.replace(".", "", 1).isdecimal()
        if has_valid_number_format:
            marks.append(float(mark_text))
```

## Project structure

```text
Student-Performance-Analyzer/
├── main.py
├── config.py
├── calculations.py
├── grading.py
├── input_handler.py
├── validation.py
├── reports.py
├── README.md
└── .gitignore
```

| Module | Responsibility | Direct project imports |
| --- | --- | --- |
| `main.py` | Prints the heading and invalid-marks message, and coordinates input, validation, calculations, grading, and reporting. | `calculations`, `config`, `grading`, `input_handler`, `reports`, `validation` |
| `config.py` | Defines the subjects, mark limits, and provisional grading scale. | None |
| `calculations.py` | Returns the total, average, and percentage from the supplied values. | None |
| `grading.py` | Maps the overall percentage to a letter grade and GPA through one private lookup. | `config` |
| `input_handler.py` | Reads the student's name, ID, and marks. Stores `None` for a malformed mark. | `config` |
| `validation.py` | Uses guard clauses to check the mark count, numeric type, and range. | `config` |
| `reports.py` | Formats and prints the supplied student result. | `config` |

## Week 4 software construction concepts

- Each module groups related work. `input_handler.py` reads marks, `validation.py` checks them, and `reports.py` formats the completed result. This separation lets a change to the report layout stay in the reporting module.
- `calculations.py` uses its parameters and can be reused on its own. Other supporting modules import the constants they need from `config.py`. The subject list and grading scale each have one home.
- `grading.py` exposes `calculate_grade()` and `calculate_gpa()`. Its private `_lookup_grade_and_gpa()` helper applies the shared table for both functions.
- `main.py` explicitly imports the functions it calls and uses the entry-point guard to start the workflow. The dependency direction keeps imports acyclic and allows each supporting module to be imported independently.

## Provisional grading scale

This is the project's provisional scale. Its alignment with the university's grading policy is unverified. GPA is mapped from the overall percentage. The grade and GPA use the percentage before it is rounded for display.

| Overall percentage | Grade | GPA |
| --- | --- | ---: |
| 85 or above | A | 4.00 |
| 80 to below 85 | A- | 3.67 |
| 75 to below 80 | B+ | 3.33 |
| 70 to below 75 | B | 3.00 |
| 65 to below 70 | B- | 2.67 |
| 60 to below 65 | C+ | 2.33 |
| 55 to below 60 | C | 2.00 |
| 50 to below 55 | D | 1.00 |
| Below 50 | F | 0.00 |

## Run the application

Open a terminal in the project folder with Python 3 available and run the following command.

```sh
python main.py
```

Enter the student's name and ID, followed by one mark for each subject. Enter whole numbers or use a decimal point for fractional marks.

## Week 4 regression testing

The modular app matched the terminal output of the committed Week 3 version (`a1b0ee2`) byte for byte across all 17 prior cases. Both versions exited with status 0 in each case. A separate `python main.py` run with `85, 90, 80` displayed a total of 255.00, 85.00%, grade A, and GPA 4.00.

| Marks | Total | Average | Percentage | Grade | GPA |
| --- | ---: | ---: | ---: | --- | ---: |
| 85, 90, 80 | 255.00 | 85.00 | 85.00% | A | 4.00 |
| 75, 80, 85 | 240.00 | 80.00 | 80.00% | A- | 3.67 |
| 60, 65, 70 | 195.00 | 65.00 | 65.00% | B- | 2.67 |
| 40, 45, 50 | 135.00 | 45.00 | 45.00% | F | 0.00 |
| 100, 100, 100 | 300.00 | 100.00 | 100.00% | A | 4.00 |
| 0, 0, 0 | 0.00 | 0.00 | 0.00% | F | 0.00 |
| 85.5, 90.25, 80.25 | 256.00 | 85.33 | 85.33% | A | 4.00 |
| 84.999, 84.999, 84.999 | 255.00 | 85.00 | 85.00% | A- | 3.67 |
| `.5` with surrounding spaces, `85.`, `90.25` | 175.75 | 58.58 | 58.58% | C | 2.00 |
| `٨٥`, 90, 80 | 255.00 | 85.00 | 85.00% | A | 4.00 |

The other seven cases each displayed `Invalid marks. Enter a number from 0 to 100 for each subject.` They used `110, 80, 90`, `-5, 70, 80`, `85, ninety, 80`, `85, [blank], 80`, `85, 90, 8.0.5`, `+85, 90, 80`, and `8.5e1, 90, 80`.

- All 18 direct grade and GPA checks matched Week 3. These covered 0%, 100%, every cutoff from 50% through 85%, and 0.01 percentage points below each cutoff.
- All 11 direct validation checks matched. `[0, 75.5, 100]` returned `True`. The wrong-length lists, malformed values, out-of-range marks, NaN, and infinity returned `False`.
- All seven modules imported in fresh Python processes with closed input and empty output. The import graph was acyclic, and the 11 function definitions matched Week 3 structurally.
- In an isolated calculation import, marks `85.5, 90.25, 80.25` gave a total of 256.0 and an average of `256.0 / 3`. A total of 200 out of 400 gave 50.0%.

## Known limitations

- Each run handles one student. If a mark is invalid, start a new run to enter it again.
- The program accepts the student name and ID as text without checking whether they are blank or follow a specific format.
- Results are displayed in the terminal and are discarded when the program ends.
- GPA is a mapping from the overall percentage. It does not account for course credit hours.
