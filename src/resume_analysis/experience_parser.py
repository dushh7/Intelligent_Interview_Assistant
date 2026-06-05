"""
experience_parser.py

Purpose:
---------
Extract experience-related information from resumes.

Features:
---------
1. Detect years of experience
2. Identify experience statements
3. Generate experience summary

Used In:
---------
Resume Analysis Module
"""

import re

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ExperienceParser:

    def __init__(self):
        logger.info(
            "ExperienceParser Initialized"
        )

    def extract_experience(
        self,
        text: str
    ):
        """
        Extract years of experience.
        """

        try:

            pattern = (
                r"(\d+)\+?\s*(year|years)"
            )

            matches = re.findall(
                pattern,
                text.lower()
            )

            years = []

            for match in matches:

                years.append(
                    int(match[0])
                )

            if years:

                max_exp = max(years)

            else:

                max_exp = 0

            logger.info(
                f"Experience Found: {max_exp} years"
            )

            return max_exp

        except Exception as e:

            logger.error(
                f"Experience extraction failed: {e}"
            )

            return 0

    def generate_summary(
        self,
        text: str
    ):
        """
        Generate experience summary.
        """

        experience = self.extract_experience(
            text
        )

        return (
            f"Candidate has approximately "
            f"{experience} years of experience."
        )