"""
validators.py

Purpose:
---------
Validation utilities for the project.

Features:
---------
1. PDF validation
2. Empty text validation
3. Resume validation
4. Answer validation
"""

import os


def validate_pdf(
    uploaded_file
):
    """
    Validate uploaded PDF file.
    """

    if uploaded_file is None:

        return False

    file_name = uploaded_file.name.lower()

    return file_name.endswith(
        ".pdf"
    )


def validate_file_path(
    file_path
):
    """
    Check whether file exists.
    """

    return os.path.exists(
        file_path
    )


def validate_text(
    text
):
    """
    Validate extracted text.
    """

    if text is None:

        return False

    if len(text.strip()) == 0:

        return False

    return True


def validate_resume_text(
    resume_text
):
    """
    Validate resume content.
    """

    if not validate_text(
        resume_text
    ):

        return False

    if len(
        resume_text.split()
    ) < 20:

        return False

    return True


def validate_answer(
    answer
):
    """
    Validate interview answer.
    """

    if not validate_text(
        answer
    ):

        return False

    if len(
        answer.split()
    ) < 3:

        return False

    return True


def validate_question(
    question
):
    """
    Validate interview question.
    """

    return validate_text(
        question
    )


def validate_score(
    score
):
    """
    Validate score range.
    """

    try:

        score = float(score)

        return 0 <= score <= 10

    except Exception:

        return False