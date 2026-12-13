"""Format and print student results and session performance reports."""

from config import MAXIMUM_SUBJECT_MARKS, MAXIMUM_TOTAL_MARKS, SUBJECTS


def display_result(student):
    print("\nStudent Result")
    print("-" * 36)
    print(f"Name: {student.get_name()}")
    print(f"Student ID: {student.get_student_id()}")
    print()

    for subject, mark in zip(SUBJECTS, student.get_marks()):
        print(f"{subject}: {mark:.2f} / {MAXIMUM_SUBJECT_MARKS}")

    total_marks = student.calculate_total()
    average_marks = student.calculate_average()
    print("-" * 36)
    print(f"Total marks: {total_marks:.2f} / {MAXIMUM_TOTAL_MARKS}")
    print(f"Average marks: {average_marks:.2f} / {MAXIMUM_SUBJECT_MARKS}")
    print(f"Percentage: {student.calculate_percentage():.2f}%")
    print(f"Grade: {student.calculate_grade()}")
    print(f"GPA: {student.calculate_gpa():.2f}")


def _format_student_summary(student):
    student_id = student.get_student_id()
    percentage = student.calculate_percentage()
    return f"{student_id} | {student.get_name()} | {percentage:.2f}%"


def display_all_students(students):
    print("\nAll Students")
    print("ID | Name | Percentage")
    for student in students:
        print(_format_student_summary(student))


def display_student_analysis(student):
    strongest_subjects = ", ".join(student.get_strongest_subjects())
    weakest_subjects = ", ".join(student.get_weakest_subjects())
    pass_status = "Pass" if student.get_pass_status() else "Fail"

    print("\nStudent Performance Analysis")
    print(f"Name: {student.get_name()}")
    print(f"Student ID: {student.get_student_id()}")
    print(f"Strongest subjects: {strongest_subjects}")
    print(f"Weakest subjects: {weakest_subjects}")
    print(f"Pass status: {pass_status}")


def display_student_comparison(first_student, second_student, comparison):
    first_percentage, second_percentage, gap, higher_performer = comparison
    first_id = first_student.get_student_id()
    second_id = second_student.get_student_id()

    print("\nStudent Comparison")
    print("ID | Name | Percentage")
    print(f"{first_id} | {first_student.get_name()} | {first_percentage:.2f}%")
    print(f"{second_id} | {second_student.get_name()} | {second_percentage:.2f}%")
    print(f"Difference: {gap:.2f} percentage points")
    if higher_performer is None:
        print("Both students have the same overall percentage.")
    else:
        higher_id = higher_performer.get_student_id()
        print(f"Higher performer: {higher_id} | {higher_performer.get_name()}")


def display_class_performance(class_average, highest_students, lowest_students):
    print("\nClass Performance")
    print(f"Class average: {class_average:.2f}%")
    print("Highest performers:")
    for student in highest_students:
        print(_format_student_summary(student))
    print("Lowest performers:")
    for student in lowest_students:
        print(_format_student_summary(student))


def display_student_ranking(rankings):
    print("\nStudent Ranking")
    print("Rank | ID | Name | Percentage")
    for rank, student in rankings:
        print(f"{rank} | {_format_student_summary(student)}")
