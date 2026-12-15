"""Coordinate the Student Performance Analyzer terminal application."""

# Week 7 (v0.7)

from input_handler import CANCEL_COMMAND, get_marks, get_student_details
from reports import (
    ClassReport,
    ComparisonReport,
    RankingReport,
    StudentAnalysisReport,
    StudentClassComparisonReport,
    StudentListReport,
    StudentReport,
    display_report,
)
from student import Student
from validation import normalize_student_id, validate_student_id


def find_student(students, student_id):
    if not validate_student_id(student_id):
        return None

    student_id = normalize_student_id(student_id)
    for student in students:
        if student.get_student_id() == student_id:
            return student
    return None


def select_student(students, prompt):
    student_id = input(prompt).strip()
    student = find_student(students, student_id)
    if student is None:
        print(f"\nStudent ID '{student_id}' was not found.")
    return student


def add_student(students):
    print(f"\nType {CANCEL_COMMAND} at any registration prompt to return to the menu.")
    student_details = get_student_details()
    if student_details is None:
        print("\nRegistration cancelled.")
        return

    student_name, student_id = student_details
    if find_student(students, student_id) is not None:
        print(f"\nStudent ID '{student_id}' already exists.")
        return

    marks = get_marks()
    if marks is None:
        print("\nRegistration cancelled.")
        return

    students.append(Student(student_id, student_name, marks))
    print(f"\nStudent '{student_id}' added successfully.")


def view_student_result(students):
    student = select_student(students, "Enter student ID: ")
    if student is not None:
        display_report(StudentReport(student))


def view_student_analysis(students):
    student = select_student(students, "Enter student ID: ")
    if student is not None:
        display_report(StudentAnalysisReport(student))


def view_student_comparison(students):
    first_student = select_student(students, "Enter first student ID: ")
    if first_student is None:
        return

    second_student = select_student(students, "Enter second student ID: ")
    if second_student is None:
        return

    if first_student is second_student:
        print("\nChoose two different students to compare.")
        return

    display_report(ComparisonReport(first_student, second_student))


def view_student_class_comparison(students):
    student = select_student(students, "Enter student ID: ")
    if student is not None:
        display_report(StudentClassComparisonReport(student, students))


def display_menu():
    print(
        "\n1. Add student\n"
        "2. View student result\n"
        "3. View all students\n"
        "4. View student performance analysis\n"
        "5. Compare two students\n"
        "6. View class performance report\n"
        "7. View student ranking\n"
        "8. Compare student with class average\n"
        "0. Exit"
    )


def main():
    """Run the menu and keep student records for the current session."""
    print("=" * 36)
    print("Student Performance Analyzer")
    print("=" * 36)

    students = []
    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("\nGoodbye.")
            return

        if choice == "1":
            add_student(students)
            continue

        if choice not in ("2", "3", "4", "5", "6", "7", "8"):
            print("\nInvalid menu choice. Choose a number from 0 to 8.")
            continue

        if not students:
            print("\nNo students have been added yet.")
            continue

        if choice == "2":
            view_student_result(students)
        elif choice == "3":
            display_report(StudentListReport(students))
        elif choice == "4":
            view_student_analysis(students)
        elif choice == "5":
            view_student_comparison(students)
        elif choice == "6":
            display_report(ClassReport(students))
        elif choice == "7":
            display_report(RankingReport(students))
        elif choice == "8":
            view_student_class_comparison(students)


if __name__ == "__main__":
    main()
