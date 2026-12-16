"""Represent one student's academic results."""

import calculations
import grading
from config import MAXIMUM_SUBJECT_MARKS, MAXIMUM_TOTAL_MARKS, PASS_MARK, SUBJECTS
from exceptions import InvalidStudentDataError
from validation import (
    normalize_student_id,
    validate_mark,
    validate_student_id,
    validate_student_name,
)


class Student:
    """Store one student's details and provide operations on their results."""

    def __init__(self, student_id, name, marks):
        """Create a student, or raise InvalidStudentDataError for invalid arguments."""
        if not validate_student_id(student_id):
            raise InvalidStudentDataError(
                "Student ID must use ASCII letters, digits, and single internal hyphens."
            )
        if not validate_student_name(name):
            raise InvalidStudentDataError(
                "Student name must contain a letter and use valid name characters."
            )
        if not isinstance(marks, (list, tuple)):
            raise InvalidStudentDataError("Student marks must be supplied as a list or tuple.")
        if len(marks) != len(SUBJECTS):
            raise InvalidStudentDataError(f"Expected {len(SUBJECTS)} marks, one for each subject.")
        for subject, mark in zip(SUBJECTS, marks):
            if not validate_mark(mark):
                raise InvalidStudentDataError(
                    f"{subject} mark must be a number from 0 to {MAXIMUM_SUBJECT_MARKS}."
                )

        self._student_id = normalize_student_id(student_id)
        self._name = name
        self._marks = list(marks)

    def get_student_id(self):
        return self._student_id

    def get_name(self):
        return self._name

    def get_marks(self):
        return self._marks.copy()

    def calculate_total(self):
        return calculations.calculate_total(self._marks)

    def calculate_average(self):
        return calculations.calculate_average(self._marks)

    def calculate_percentage(self):
        percentage = calculations.calculate_percentage(
            self.calculate_total(), MAXIMUM_TOTAL_MARKS
        )
        assert 0 <= percentage <= 100, "Student percentage must be between 0 and 100."
        return percentage

    def calculate_grade(self):
        return grading.calculate_grade(self.calculate_percentage())

    def calculate_gpa(self):
        return grading.calculate_gpa(self.calculate_percentage())

    def get_strongest_subjects(self):
        highest_mark = max(self._marks)
        return [
            subject for subject, mark in zip(SUBJECTS, self._marks) if mark == highest_mark
        ]

    def get_weakest_subjects(self):
        lowest_mark = min(self._marks)
        return [
            subject for subject, mark in zip(SUBJECTS, self._marks) if mark == lowest_mark
        ]

    def get_pass_status(self):
        """Return True if every subject mark meets the pass mark."""
        return all(mark >= PASS_MARK for mark in self._marks)
