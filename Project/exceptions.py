"""Recoverable errors for the Student Performance Analyzer."""


class StudentAnalyzerError(Exception):
    """Base exception for recoverable application errors."""


class InvalidStudentDataError(StudentAnalyzerError):
    """Raised when student data fails the construction rules."""


class DuplicateStudentError(StudentAnalyzerError):
    """Raised when a registration uses an existing student ID."""


class StudentNotFoundError(StudentAnalyzerError):
    """Raised when a required lookup cannot find the requested student ID."""
