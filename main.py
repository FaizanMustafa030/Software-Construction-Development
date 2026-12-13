# Student Performance Analyzer
# Week 1 (v0.1)

maximum_subject_marks = 100
number_of_subjects = 3
maximum_total_marks = maximum_subject_marks * number_of_subjects

print("=" * 36)
print("Student Performance Analyzer")
print("=" * 36)

student_name = input("Student name: ").strip()
student_id = input("Student ID: ").strip()

print(f"\nEnter marks out of {maximum_subject_marks} for each subject.")
python_marks_input = input("Python: ").strip()
database_marks_input = input("Database: ").strip()
software_engineering_marks_input = input("Software Engineering: ").strip()

# Check for digits with an optional decimal point before converting the marks.
marks_are_numeric = (
    python_marks_input.replace(".", "", 1).isdecimal()
    and database_marks_input.replace(".", "", 1).isdecimal()
    and software_engineering_marks_input.replace(".", "", 1).isdecimal()
)

marks_are_valid = False
if marks_are_numeric:
    python_marks = float(python_marks_input)
    database_marks = float(database_marks_input)
    software_engineering_marks = float(software_engineering_marks_input)

    marks_are_valid = (
        0 <= python_marks <= maximum_subject_marks
        and 0 <= database_marks <= maximum_subject_marks
        and 0 <= software_engineering_marks <= maximum_subject_marks
    )

if marks_are_valid:
    total_marks = python_marks + database_marks + software_engineering_marks
    average_marks = total_marks / number_of_subjects
    percentage = total_marks / maximum_total_marks * 100

    print("\nStudent Result")
    print("-" * 36)
    print(f"Name: {student_name}")
    print(f"Student ID: {student_id}")
    print()
    print(f"Python: {python_marks:.2f} / {maximum_subject_marks}")
    print(f"Database: {database_marks:.2f} / {maximum_subject_marks}")
    print(f"Software Engineering: {software_engineering_marks:.2f} / {maximum_subject_marks}")
    print("-" * 36)
    print(f"Total marks: {total_marks:.2f} / {maximum_total_marks}")
    print(f"Average marks: {average_marks:.2f} / {maximum_subject_marks}")
    print(f"Percentage: {percentage:.2f}%")
else:
    print(f"\nInvalid marks. Enter a number from 0 to {maximum_subject_marks} for each subject.")
