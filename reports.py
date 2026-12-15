"""Generate and display student and class performance reports."""

from abc import ABC, abstractmethod

from analysis import (
    calculate_class_average,
    compare_student_with_class,
    compare_students,
    find_highest_performing_students,
    find_lowest_performing_students,
    rank_students,
)
from config import MAXIMUM_SUBJECT_MARKS, MAXIMUM_TOTAL_MARKS, SUBJECTS


class Report(ABC):
    """Define the public interface for a read-only report."""

    @abstractmethod
    def generate(self):
        """Return formatted text without printing, prompting, or changing records."""


def display_report(report):
    """Print the text generated through the report interface."""
    print(report.generate())


def _format_student_identity(student):
    return f"{student.get_student_id()} | {student.get_name()}"


def _format_student_summary(student):
    percentage = student.calculate_percentage()
    return f"{_format_student_identity(student)} | {percentage:.2f}%"


def _format_pass_status(student):
    return "Pass" if student.get_pass_status() else "Fail"


class StudentReport(Report):
    def __init__(self, student):
        self._student = student

    def generate(self):
        student = self._student
        lines = [
            "",
            "Student Result",
            "-" * 36,
            f"Name: {student.get_name()}",
            f"Student ID: {student.get_student_id()}",
            "",
        ]
        for subject, mark in zip(SUBJECTS, student.get_marks()):
            lines.append(f"{subject}: {mark:.2f} / {MAXIMUM_SUBJECT_MARKS}")

        total_marks = student.calculate_total()
        average_marks = student.calculate_average()
        lines.extend([
            "-" * 36,
            f"Total marks: {total_marks:.2f} / {MAXIMUM_TOTAL_MARKS}",
            f"Average marks: {average_marks:.2f} / {MAXIMUM_SUBJECT_MARKS}",
            f"Percentage: {student.calculate_percentage():.2f}%",
            f"Grade: {student.calculate_grade()}",
            f"GPA: {student.calculate_gpa():.2f}",
        ])
        return "\n".join(lines)


class StudentListReport(Report):
    def __init__(self, students):
        self._students = list(students)

    def generate(self):
        lines = ["", "All Students", "ID | Name | Percentage"]
        for student in self._students:
            lines.append(_format_student_summary(student))
        return "\n".join(lines)


class StudentAnalysisReport(Report):
    def __init__(self, student):
        self._student = student

    def generate(self):
        student = self._student
        strongest_subjects = ", ".join(student.get_strongest_subjects())
        weakest_subjects = ", ".join(student.get_weakest_subjects())
        return "\n".join([
            "",
            "Student Performance Analysis",
            f"Name: {student.get_name()}",
            f"Student ID: {student.get_student_id()}",
            f"Strongest subjects: {strongest_subjects}",
            f"Weakest subjects: {weakest_subjects}",
            f"Pass status: {_format_pass_status(student)}",
        ])


class ClassReport(Report):
    def __init__(self, students):
        self._students = list(students)

    def generate(self):
        students = self._students
        class_average = calculate_class_average(students)
        if class_average is None:
            return "\nClass Performance\nNo students have been added yet."

        total_students = len(students)
        passed_students = sum(student.get_pass_status() for student in students)
        failed_students = total_students - passed_students
        lines = [
            "",
            "Class Performance",
            f"Class average: {class_average:.2f}%",
            f"Total students: {total_students}",
            f"Passed students: {passed_students}",
            f"Failed students: {failed_students}",
            "Highest performers:",
        ]
        for student in find_highest_performing_students(students):
            lines.append(_format_student_summary(student))
        lines.append("Lowest performers:")
        for student in find_lowest_performing_students(students):
            lines.append(_format_student_summary(student))

        columns = "ID | Name | Percentage | Total | Average | Grade | GPA | Status"
        lines.extend(["", "Student results:", columns])
        for student in students:
            lines.append(
                f"{_format_student_summary(student)} | "
                f"{student.calculate_total():.2f} | {student.calculate_average():.2f} | "
                f"{student.calculate_grade()} | {student.calculate_gpa():.2f} | "
                f"{_format_pass_status(student)}"
            )
        return "\n".join(lines)


class ComparisonReport(Report):
    def __init__(self, first_student, second_student):
        self._first_student = first_student
        self._second_student = second_student

    def generate(self):
        first = self._first_student
        second = self._second_student
        first_percentage, second_percentage, gap, higher_performer = compare_students(
            first, second
        )

        lines = ["", "Student Comparison", "ID | Name | Percentage | Grade | GPA"]
        for student, percentage in ((first, first_percentage), (second, second_percentage)):
            lines.append(
                f"{_format_student_identity(student)} | {percentage:.2f}% | "
                f"{student.calculate_grade()} | {student.calculate_gpa():.2f}"
            )

        lines.append(f"Difference: {gap:.2f} percentage points")
        if higher_performer is None:
            lines.append("Both students have the same overall percentage.")
        else:
            lines.append(f"Higher performer: {_format_student_identity(higher_performer)}")
        return "\n".join(lines)


class RankingReport(Report):
    def __init__(self, students):
        self._students = list(students)

    def generate(self):
        lines = ["", "Student Ranking", "Rank | ID | Name | Percentage"]
        for rank, student in rank_students(self._students):
            lines.append(f"{rank} | {_format_student_summary(student)}")
        return "\n".join(lines)


class StudentClassComparisonReport(Report):
    def __init__(self, student, students):
        self._student = student
        self._students = list(students)

    def generate(self):
        student = self._student
        percentage, class_average, difference = compare_student_with_class(
            student, self._students
        )
        lines = [
            "",
            "Student vs Class Average",
            f"Name: {student.get_name()}",
            f"Student ID: {student.get_student_id()}",
            f"Student percentage: {percentage:.2f}%",
        ]
        if class_average is None:
            lines.append("No students have been added yet.")
            return "\n".join(lines)

        if difference > 0:
            position = "Above class average"
        elif difference < 0:
            position = "Below class average"
        else:
            position = "Equal to class average"

        lines.extend([
            f"Class average: {class_average:.2f}%",
            f"Difference: {difference:+.2f} percentage points",
            f"Position: {position}",
        ])
        return "\n".join(lines)
