"""Represent one student's academic results."""

import calculations
import grading
from config import MAXIMUM_TOTAL_MARKS, PASS_MARK, SUBJECTS


class Student:
    """Store one student's details and provide operations on their results."""

    def __init__(self, student_id, name, marks):
        """Create a student from a list of valid marks in subject order."""
        self._student_id = student_id
        self._name = name
        self._marks = marks.copy()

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
        return calculations.calculate_percentage(self.calculate_total(), MAXIMUM_TOTAL_MARKS)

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
