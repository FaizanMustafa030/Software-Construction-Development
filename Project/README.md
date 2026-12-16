# Student Performance Analyzer

Student Performance Analyzer is a Python terminal application that calculates results in three subjects and compares the performance of students in the same session. The project grows incrementally with the weekly lectures.

## Course information

- **Course** — Software Construction and Development
- **University** — Superior University Gold Campus
- **Instructor** — Mr. Muhammad Qasim
- **Current version** — Week 8 (v0.8)
- **Week 8 topic** — Exception and Error Handling

## Group members

| Member | Student ID | Assigned role |
| --- | --- | --- |
| Faizan | SU92-BSSEM-S24-030 | Development and Code Structure |
| Moiz | SU92-BSSEM-S24-025 | Development and Code Quality |

## Current features

- Uses a repeating menu to add students and find results by student ID. Each ID can appear once per session.
- Accepts marks from 0 to 100 for Python, Database, and Software Engineering.
- Retries invalid names, IDs, and individual marks. Registration can be cancelled from any prompt.
- Stores IDs in uppercase and uses case-insensitive lookup and duplicate detection.
- Returns recoverable registration and lookup errors to the menu and exits cleanly on EOF or Ctrl+C.
- Shows each subject mark, the total out of 300, the average, and the percentage.
- Adds a letter grade and GPA based on the overall percentage. Numeric results are displayed to two decimal places.
- Lists students and shows their strongest and weakest subjects and subject-level pass status.
- Compares two students, calculates the class average, identifies all highest and lowest performers, and ranks the class.
- Shows class pass and fail counts, a result summary for each student, and each selected student's position relative to the class average.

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
├── student.py
├── analysis.py
├── exceptions.py
├── README.md
└── .gitignore
```

| Module | Responsibility | Direct imports |
| --- | --- | --- |
| `main.py` | Runs the menu, coordinates registration and lookup, and handles recoverable workflow errors and interruptions. | `exceptions`, `input_handler`, `reports`, `student`, `validation` |
| `config.py` | Defines the subjects, mark limits, provisional grading scale, and subject pass mark. | None |
| `calculations.py` | Calculates totals, averages, and percentages with reusable arithmetic contracts. | `collections.abc`, `math` (standard library) |
| `grading.py` | Checks the percentage contract and maps the value to a letter grade and GPA through one private lookup. | `config` |
| `input_handler.py` | Validates registration input, retries invalid fields, and handles cancellation. | `config`, `validation` |
| `validation.py` | Checks the range, type, presence, and format of student data and normalizes valid IDs. | `unicodedata` (standard library), `config` |
| `reports.py` | Defines the `Report` interface and its concrete generators. `display_report()` prints the returned text. | `abc` (standard library), `analysis`, `config` |
| `student.py` | Validates construction arguments, copies marks, and provides methods for academic results. | `calculations`, `config`, `exceptions`, `grading`, `validation` |
| `analysis.py` | Returns class averages, highest and lowest performers, competition rankings, and student or class comparison data. | `calculations` |
| `exceptions.py` | Defines recoverable error types shared by registration and lookup. | None |

## Week 4 software construction concepts

Week 4 covered Modularity and Separation of Concerns and used *Code Complete*, 2nd Edition, Chapter 5, “Design in Construction”.

- Each module groups related work. `input_handler.py` reads marks, `validation.py` checks them, and `reports.py` formats the completed result. This separation lets a change to the report layout stay in the reporting module.
- `calculations.py` uses its parameters and can be reused on its own. Other supporting modules import the constants they need from `config.py`. The subject list and grading scale each have one home.
- `grading.py` exposes `calculate_grade()` and `calculate_gpa()`. Its private `_lookup_grade_and_gpa()` helper applies the shared table for both functions.
- `main.py` explicitly imports the functions it calls and uses the entry-point guard to start the workflow. The dependency direction keeps imports acyclic and allows each supporting module to be imported independently.

## Week 5 software construction concepts

Week 5 covered Classes and Objects and used *Code Complete*, 2nd Edition, Chapter 6, “Working Classes”.

The `Student` class represents one student's academic record. The constructor `__init__(self, student_id, name, marks)` receives a list of marks in subject order that has already passed `validate_marks()`. It stores `_student_id`, `_name`, and its own copy of `_marks` on `self`, the particular object on which a method is called. The leading underscores mark these attributes as internal by convention.

| Public methods | Responsibility |
| --- | --- |
| `get_student_id()`, `get_name()`, `get_marks()` | Return student information. `get_marks()` returns a copy. |
| `calculate_total()`, `calculate_average()`, `calculate_percentage()` | Reuse the existing calculation functions for the student's marks. |
| `calculate_grade()`, `calculate_gpa()` | Reuse the grading functions with the student's overall percentage. |
| `get_strongest_subjects()`, `get_weakest_subjects()` | Return every tied subject name in the original subject order. |
| `get_pass_status()` | Returns `True` when every subject meets the pass mark and `False` otherwise. |

Each `Student` owns an independent marks list, even when two objects receive the same list. The copies at construction and access keep both objects' marks intact in this example.

```python
from student import Student

original_marks = [85, 90, 80]
first = Student("S005", "Copy Example A", original_marks)
second = Student("S006", "Copy Example B", original_marks)

original_marks[0] = 0
marks_from_first = first.get_marks()
marks_from_first[1] = 0

print(first.get_marks())   # [85, 90, 80]
print(second.get_marks())  # [85, 90, 80]
```

The menu manages the list of objects. Student methods handle individual results, analysis functions return class data, and report functions present the results in the terminal.

## Week 6 software construction concepts

`Report` is an abstract base class built on Python's `ABC`. Its public `generate()` method defines the behavior every report provides. A caller can request a formatted string through the same interface for any report. Generation is read-only, and terminal input and output belong to the caller.

```text
Report (abstract)
├── StudentReport
├── StudentListReport
├── StudentAnalysisReport
├── ClassReport
├── ComparisonReport
├── RankingReport
└── StudentClassComparisonReport
```

Each subclass inherits the public interface and overrides `generate()` for its own view. `StudentReport.generate()` builds a marks table and an individual result. `RankingReport.generate()` uses `rank_students()` to build competition rankings. The loop below demonstrates runtime polymorphism. `display_report()` calls the same method on each object, and Python selects the override belonging to that object's class.

```python
from reports import ClassReport, StudentReport, display_report
from student import Student

student = Student("S001", "Sample Student A", [85, 90, 80])
for report in (StudentReport(student), ClassReport([student])):
    display_report(report)
```

A `StudentReport` is a `Report` through inheritance. It has a `Student` through composition because the constructor receives and stores that student. Collection reports make a shallow copy of the supplied collection and read the shared `Student` objects through their public methods. This keeps formatting in the report module, academic results in the student and analysis modules, and menu decisions in `main.py`.

## Week 7 defensive programming

The Week 7 reference was *Code Complete*, 2nd Edition, Chapter 8.

Validation checks external input before the application creates a `Student`. Each rejected entry gets feedback at the prompt it came from. Registration appends the record only after the details and all three marks are accepted and the ID is available.

| Dimension | Rule applied |
| --- | --- |
| Type | Names and IDs are strings. Individual marks are exactly `int` or `float`, which excludes Boolean values. The marks collection is a list or tuple. |
| Presence | Names and IDs require text. The marks collection must contain exactly one value per configured subject. |
| Format | Names require at least one Unicode letter and allow combining accents, spaces, hyphens, apostrophes, periods, and middle dots. Control characters, digits, and other unsupported symbols are rejected. IDs use ASCII letters and digits, with single hyphens allowed between groups. |
| Range | Each mark must be between 0 and 100 inclusive. NaN, infinities, and values outside the interval are rejected. |

`validate_student_name()`, `validate_student_id()`, `validate_mark()`, and `validate_marks()` return Boolean results. `normalize_student_id()` trims and uppercases a validated ID. Registration and lookup use this form, so `S001` and `s001` identify the same student. `SU92-BSSEM-S24-030` and `S001` both meet the project format. The ID format, grading scale, and pass mark are provisional project policies whose alignment with official university policy is unverified.

### Before and after

Week 6 stored `None` for malformed mark text and rejected the registration after all marks were entered. Week 7 checks the format before conversion, checks the range after conversion, and repeats just the invalid subject prompt. Week 6 compared IDs as entered after trimming. Week 7 validates and normalizes IDs before lookup.

```python
if not validate_student_id(student_id):
    return None

student_id = normalize_student_id(student_id)
```

### Preconditions, postconditions, and assertions

- `Student` expects a valid name and ID and one valid mark per subject in order. Its constructor checks those preconditions and stores a normalized ID and a copy of the marks.
- `calculate_total()` expects an iterable of finite integers or floats. `calculate_average()` also requires a nonempty numeric collection, and its result must lie between the smallest and largest input values within floating-point tolerance. The same average function works for subject marks and class percentages.
- `calculate_percentage()` expects a finite total and a positive finite maximum. `Student.calculate_percentage()` checks the student-specific postcondition of 0 to 100. The grading functions require an input within that same interval.

Week 7 used the first assertion below for a constructor precondition. The percentage postcondition in the second line still checks an internal calculation invariant.

```python
assert validate_marks(marks), "Student requires valid marks for every subject."
assert 0 <= percentage <= 100, "Student percentage must be between 0 and 100."
```

Input validation uses ordinary conditions to reject data and guide the user. Assertions signal programming defects in internal calls. Python can disable assertions with `-O`, and the menu still applies the same input checks in that mode.

## Week 8 exception and error handling

Week 7 used constructor assertions for invalid arguments and returned `None` during optional lookup. Week 8 keeps optional lookup and adds a required lookup that raises an exception. The `Student` constructor now uses explicit data errors that remain active under `python -O`.

```text
Exception
└── StudentAnalyzerError
    ├── InvalidStudentDataError
    ├── DuplicateStudentError
    └── StudentNotFoundError
```

| Exception | Where it is raised | Where it is handled |
| --- | --- | --- |
| `InvalidStudentDataError` | `Student` rejects invalid names, IDs, or marks. | It propagates through `register_student()` to `add_student()`, which prints the reason and returns to the menu. |
| `DuplicateStudentError` | The availability check detects an existing normalized ID before marks are requested and at the registration operation. | `add_student()` prints the duplicate ID message and returns to the menu. |
| `StudentNotFoundError` | `require_student()` fails to find a requested ID. | `select_student()` prints the reason and suggests option 3 to check registered IDs. |
| `TypeError` | Calculation and grading functions reject unsupported types, including Boolean numeric arguments. | The caller receives the error. |
| `ValueError` | Calculation and grading reject invalid numeric values. `float()` can also signal conversion failure. | Calculation and grading errors propagate to the caller. `get_marks()` catches a conversion failure and retries that subject. |
| `EOFError`, `KeyboardInterrupt` | Terminal input ends or the session is interrupted. | `run_application()` ends the session and returns its exit status. |

The operation that detects invalid data raises a specific error. The workflow that can recover handles it. Registration appends a record after successful construction, so a propagated constructor error leaves the existing records intact.

```python
if len(marks) != len(SUBJECTS):
    raise InvalidStudentDataError(f"Expected {len(SUBJECTS)} marks, one for each subject.")
```

Ordinary format checks still reject unsupported mark text before conversion. The narrow conversion handler covers a `ValueError` that occurs after that check. A long digit string that converts to infinity is rejected by the existing range check.

```python
try:
    mark = float(mark_text)
except ValueError:
    print(f"Could not convert the {subject} mark. Enter a whole number or decimal.")
    continue
```

The required lookup raises on failure, and the selection workflow handles that one exception.

```python
try:
    return require_student(students, student_id)
except StudentNotFoundError as error:
    print(f"\n{error}")
    return None
```

Calculation contracts accept finite integer or floating-point values. An average also requires a nonempty collection, and a percentage requires a positive maximum. Grading accepts finite percentages from 0 to 100. Assertions still check the computed mean and the student's percentage as internal postconditions. The application holds records in memory and owns no file or connection that would require cleanup in a `finally` block.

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

### Provisional subject-level pass policy

A student passes when every subject mark is **50 or above**. This is a provisional project rule whose alignment with the university's policy is unverified. The overall letter grade and the subject-level pass status are separate measures. For example, marks of `40, 50, 60` yield an overall grade of D and a subject-level status of Fail.

## Run the application

Open a terminal in the project folder with Python 3 available and run the following command.

```sh
python main.py
```

| Option | Action |
| --- | --- |
| 1 | Add a student by entering a name, a unique ID, and three marks. |
| 2 | View one student's detailed result by ID. |
| 3 | List all students with their overall percentages. |
| 4 | View a student's strongest and weakest subjects and pass status by ID. |
| 5 | Compare two different students' percentages, grades, and GPAs. |
| 6 | View the class average, high and low performers, pass and fail counts, and a summary for every student. |
| 7 | View student rankings from highest to lowest. |
| 8 | Compare a student's percentage with the class average and show the signed gap. |
| 0 | Exit the application. |

Enter unsigned whole numbers or use a decimal point for fractional marks. An invalid value repeats its field prompt. Type `/cancel` at any name, ID, or mark prompt during registration to return to the menu and discard the incomplete record. The command accepts surrounding whitespace and either letter case. A duplicate ID returns to the menu before marks are requested.

| How the application ends | Message | Exit status |
| --- | --- | ---: |
| Option `0` | `Goodbye.` | 0 |
| End of input (EOF) | `Input ended. Exiting.` | 1 |
| Ctrl+C | `Interrupted by Ctrl+C. Exiting.` | 130 |

Class averages use the students' overall percentages. Comparisons and rankings use percentages before rounding for display. Equal percentages share a competition rank, so a class with two students tied for first has ranks `1, 1, 3`.

Option 8 uses the full session class, including the selected student. A positive gap means above average, a negative gap means below average, and zero means equal. For an empty collection, `compare_student_with_class()` returns the student's percentage followed by `None` for the average and the gap.

## Week 8 verification

- All 47 exact exception-type and message checks passed in regular Python and again under `python -O`. They covered the custom errors, constructor and registration contracts, invalid calculation types and values, and invalid grading percentages. The terminal validation and recovery session produced identical output in both modes.
- Invalid names, IDs, marks, and menu choices recovered. Duplicate and unknown IDs showed their error messages. Cancelled registration, same-student comparisons, and empty-class requests left valid records intact.
- A temporary test forced `float()` to raise `ValueError` on mark text that passed the format check. The affected subject retried, the accepted fields stayed intact, and a second registration could cancel after the same failure. A 400-digit input that converted to infinity was rejected by the range check.
- Real EOF at the menu and mid-registration exited with status `1`. A controlled `KeyboardInterrupt` during marks entry exited with status `130`. Both printed a short message without a traceback or partial record. Option `0` exited with status `0`.
- The sample session matched committed Week 7 (`b66ce35`) output exactly across all seven reports. It displayed a 70.00% class average, S001 highest, S003 lowest, 2 passes, 1 failure, ranks S001, S002, S003, and gaps of +15.00, +5.00, and −20.00 percentage points. All 18 grade and GPA boundaries and endpoints, mark limits, tied rankings, and marks copying also passed.
- All seven report subclasses generated text without interactive side effects or record changes, and `Report` remained abstract. All ten modules imported independently with closed input and empty output. The import graph was acyclic.

## Week 7 verification

| Check | Accepted | Rejected |
| --- | --- | --- |
| Mark boundaries | 0, 1, 49.99, 50, 99.99, 100 | −1, 101 |
| Mark types and presence | A three-mark list and tuple | `None`, `True`, `False`, numeric text, NaN, both infinities, empty and wrong-length collections, strings and dictionaries as collections |
| Names | `Alice`, `Sample Student A`, `Zoë 李`, `Anne-Marie O'Neil`, decomposed `José`, `A. B.` | Empty or whitespace-only text, `123`, control characters, `Alice@`, `None` |
| IDs | Both group IDs, `S001`, `s001`, and ` s001 ` | Blank text, `S@001`, `S 001`, `-S001`, `S001-`, `S--001`, non-ASCII letters, `None` |

- Terminal tests corrected an invalid name and ID, retried nonnumeric and out-of-range marks, rejected a duplicate `s001` after registering `S001`, and cancelled at each registration stage. The list contained only the accepted record. The same session produced identical results with assertions disabled under `python -O`.
- Twelve isolated calls triggered the expected `AssertionError` messages for contract violations. They covered empty and nonnumeric averages, zero and negative maxima, invalid constructor data, invalid grading percentages, and both calculation postconditions. Valid calculations returned a total of 255 and a class average of 70.
- The three-student session matched Week 6 (`3f8fe22`) across all seven report options after removing the new registration guidance. It showed a 70.00% class average, 2 passes, 1 failure, and the ranking S001, S002, S003. The class gaps were +15.00, +5.00, and −20.00 percentage points.
- All 18 grade and GPA cutoff and endpoint checks matched Week 6. Student method results, the pass boundary, marks copies, strongest and weakest ties, competition ranking, and above, below, and equal class comparisons passed. All seven report classes matched Week 6 and `Report` remained abstract.
- All nine modules imported independently with closed input and empty output. The import graph was acyclic. Empty-class requests, unknown IDs, invalid menu choices, same-student comparisons, and normal exit were also exercised.

## Week 6 verification

The terminal reported a **70.00%** class average for the three sample students, with **3 students**, **2 passed**, and **1 failed**. S001 was highest, S003 was lowest, and the ranking was S001, S002, S003. The class report included all three individual summaries. Comparing S002 with S001 showed both grades and GPAs and a **10.00 percentage-point** lead for S001.

| Student and class | Student percentage | Class average | Gap in percentage points | Position |
| --- | ---: | ---: | ---: | --- |
| S001 in the sample class | 85.00% | 70.00% | +15.00 | Above |
| S002 in the sample class | 75.00% | 70.00% | +5.00 | Above |
| S003 in the sample class | 50.00% | 70.00% | -20.00 | Below |
| S002 in a class of one | 75.00% | 75.00% | +0.00 | Equal |

- Python rejected `Report()` with a `TypeError`. All seven concrete classes overrode `generate()`, returned strings with `input()` disabled and empty stdout and stderr, and worked through the same `display_report()` function. Student records and list order stayed intact. Reordering and extending a supplied list left the four collection reports' outputs intact.
- The existing menu workflow matched Week 5 (`72a8487`) after accounting for renamed option 6 and added option 8. Individual results, student analysis, the student list, and tied rankings matched the previous report text. All 18 grade and GPA boundary and endpoint checks matched Week 5, and the marks copy test retained `[85, 90, 80]`.
- Tied percentages displayed a tie and produced ranks `1, 1, 3`. Empty class requests, unknown and duplicate IDs, invalid marks and menu choices, and same-student comparisons returned to the menu with feedback. Option `0` exited with status `0`.
- All nine modules imported in fresh Python processes with closed input and empty output. The project import graph was acyclic.

## Week 5 verification

The three fictional records produced these results in both direct method calls and a terminal session.

| Student | Marks | Total | Average | Percentage | Grade / GPA | Strongest | Weakest | Status |
| --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |
| S001, Sample Student A | 85, 90, 80 | 255.00 | 85.00 | 85.00% | A / 4.00 | Database | Software Engineering | Pass |
| S002, Sample Student B | 70, 75, 80 | 225.00 | 75.00 | 75.00% | B+ / 3.33 | Software Engineering | Python | Pass |
| S003, Sample Student C | 40, 50, 60 | 150.00 | 50.00 | 50.00% | D / 1.00 | Software Engineering | Python | Fail |

- The class average was `70.00%`. S001 was highest, S003 was lowest, and the ranks were S001, S002, S003. Comparing S002 with S001 showed S001 ahead by `10.00` percentage points.
- Tied highs and lows included every matching student. The terminal showed ranks `1, 1, 3` and a comparison gap of `0.00` for equal percentages. A separate check confirmed that `84.999%` ranks below `85%` even when both display as `85.00%`. Tied subject names appeared in subject order.
- Empty menu requests, unknown and duplicate IDs, invalid marks, invalid menu choices, and same-student comparisons displayed feedback and returned to the menu. Option `0` printed `Goodbye.` and exited with status `0`.
- Changing the original marks list and a returned copy left both independently constructed objects' stored marks intact. A student with `[50, 50, 50]` passed.
- All 18 grading cutoff and endpoint checks matched the Week 4 version (`3852808`). Four individual result reports also matched Week 4 exactly, including the report for marks of `84.999` in all subjects.
- All nine modules imported in separate Python processes with closed input and empty output. The import graph was acyclic.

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

- Student records are held in memory and discarded when the program ends.
- The project ID format checks syntax and uniqueness within the current session. It has no connection to university enrollment records.
- GPA is mapped from the overall percentage without credit-hour weighting.
- Two close percentages can display the same value while receiving different ranks.
