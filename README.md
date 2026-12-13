# Student Performance Analyzer

Student Performance Analyzer is a Python terminal application that calculates and displays a student's results in three subjects. The project grows incrementally with the weekly lectures.

## Course information

- **Course** — Software Construction and Development
- **University** — Superior University Gold Campus
- **Instructor** — Mr. Muhammad Qasim
- **Current version** — Week 1 (v0.1)
- **Week 1 topic** — Introduction to Software Construction

## Group members

| Member | Student ID | Assigned role |
| --- | --- | --- |
| Faizan | SU92-BSSEM-S24-030 | Development and Code Structure |
| Moiz | SU92-BSSEM-S24-025 | Development and Code Quality |

## Current features

- Displays the application heading and prompts for the student's name and ID.
- Accepts marks from 0 to 100 for Python, Database, and Software Engineering.
- Displays an invalid marks message when an entry is out of range or has an invalid format.
- Shows each subject mark, the total out of 300, the average, and the percentage. Calculated results are displayed to two decimal places.

## Software construction concepts applied

- Meaningful variable names and consistent indentation make the code easier to follow.
- The subject maximum and subject count are defined once and reused in validation and calculations.
- Input is checked before marks are converted and results are calculated.
- A short comment explains the check for numeric input.

## Run the application

Open a terminal in the project folder with Python 3 available and run the following command.

```sh
python main.py
```

Enter the student's name and ID, followed by one mark for each subject. Enter whole numbers or use a decimal point for fractional marks.

## Known limitations

- Each run handles one student. If a mark is invalid, start a new run to enter it again.
- The program accepts the student name and ID as text without checking whether they are blank or follow a specific format.
- Results are displayed in the terminal and are discarded when the program ends. Grades and GPA are outside the scope of Week 1.
