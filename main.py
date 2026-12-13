"""Coordinate the Student Performance Analyzer terminal application."""

# Week 5 (v0.5)

from analysis import (
    calculate_class_average,
    compare_students,
    find_highest_performing_students,
    find_lowest_performing_students,
    rank_students,
)
from config import MAXIMUM_SUBJECT_MARKS
from input_handler import get_marks, get_student_details
from reports import (
    display_all_students,
    display_class_performance,
    display_result,
    display_student_analysis,
    display_student_comparison,
    display_student_ranking,
)
from student import Student
from validation import validate_marks


def find_student(students, student_id):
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
    student_name, student_id = get_student_details()
    if find_student(students, student_id) is not None:
        print(f"\nStudent ID '{student_id}' already exists.")
        return

    marks = get_marks()
    if not validate_marks(marks):
        print(
            f"\nInvalid marks. Enter a number from 0 to {MAXIMUM_SUBJECT_MARKS} "
            "for each subject."
        )
        return

    students.append(Student(student_id, student_name, marks))
    print(f"\nStudent '{student_id}' added successfully.")


def view_student_result(students):
    student = select_student(students, "Enter student ID: ")
    if student is not None:
        display_result(student)


def view_student_analysis(students):
    student = select_student(students, "Enter student ID: ")
    if student is not None:
        display_student_analysis(student)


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

    comparison = compare_students(first_student, second_student)
    display_student_comparison(first_student, second_student, comparison)


def display_menu():
    print(
        "\n1. Add student\n"
        "2. View student result\n"
        "3. View all students\n"
        "4. View student performance analysis\n"
        "5. Compare two students\n"
        "6. View class performance\n"
        "7. View student ranking\n"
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

        if choice not in ("2", "3", "4", "5", "6", "7"):
            print("\nInvalid menu choice. Choose a number from 0 to 7.")
            continue

        if not students:
            print("\nNo students have been added yet.")
            continue

        if choice == "2":
            view_student_result(students)
        elif choice == "3":
            display_all_students(students)
        elif choice == "4":
            view_student_analysis(students)
        elif choice == "5":
            view_student_comparison(students)
        elif choice == "6":
            display_class_performance(
                calculate_class_average(students),
                find_highest_performing_students(students),
                find_lowest_performing_students(students),
            )
        elif choice == "7":
            display_student_ranking(rank_students(students))


if __name__ == "__main__":
    main()
