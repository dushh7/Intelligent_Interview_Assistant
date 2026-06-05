"""
metadata_extractor.py

Purpose:
---------
Extract important metadata from resume text.

Features:
---------
1. Extract Name
2. Extract Email
3. Extract Phone Number
4. Extract LinkedIn URL
5. Extract GitHub URL
6. Extract Skills
7. Return structured metadata

Used In:
---------
Module 1 - Resume Parsing
Module 2 - Resume Analysis
Module 3 - Resume Summary
"""

import re

from src.utils.logger import get_logger

logger = get_logger(__name__)


class MetadataExtractor:

    def __init__(self):
        pass

    def extract_metadata(
        self,
        resume_text: str
    ):
        """
        Extract metadata from resume text.
        """

        try:

            metadata = {
                "name": self.extract_name(
                    resume_text
                ),
                "email": self.extract_email(
                    resume_text
                ),
                "phone": self.extract_phone(
                    resume_text
                ),
                "linkedin": self.extract_linkedin(
                    resume_text
                ),
                "github": self.extract_github(
                    resume_text
                )
            }

            logger.info(
                "Metadata extracted successfully."
            )

            return metadata

        except Exception as e:

            logger.error(
                f"Metadata extraction failed: {e}"
            )

            return {}

    def extract_name(
        self,
        text
    ):
        """
        Extract candidate name.
        Assumes first line contains name.
        """

        try:

            lines = text.split("\n")

            for line in lines:

                cleaned = line.strip()

                if len(cleaned) > 2:

                    return cleaned

            return "Not Found"

        except:
            return "Not Found"

    def extract_email(
        self,
        text
    ):
        """
        Extract email address.
        """

        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

        match = re.search(
            pattern,
            text
        )

        return match.group() if match else "Not Found"

    def extract_phone(
        self,
        text
    ):
        """
        Extract phone number.
        """

        pattern = r"(\+?\d[\d\s\-]{8,15}\d)"

        match = re.search(
            pattern,
            text
        )

        return match.group() if match else "Not Found"

    def extract_linkedin(
        self,
        text
    ):
        """
        Extract LinkedIn URL.
        """

        pattern = r"(https?://)?(www\.)?linkedin\.com/[^\s]+"

        match = re.search(
            pattern,
            text
        )

        return match.group() if match else "Not Found"

    def extract_github(
        self,
        text
    ):
        """
        Extract GitHub URL.
        """

        pattern = r"(https?://)?(www\.)?github\.com/[^\s]+"

        match = re.search(
            pattern,
            text
        )

        return match.group() if match else "Not Found"


if __name__ == "__main__":

    sample_resume = """
    Dushyan S

    Email: dushyan@gmail.com
    Phone: +91 9876543210

    LinkedIn:
    https://linkedin.com/in/dushyan

    GitHub:
    https://github.com/dushyan
    """

    extractor = MetadataExtractor()

    metadata = extractor.extract_metadata(
        sample_resume
    )

    print("\nExtracted Metadata:\n")

    for key, value in metadata.items():
        print(f"{key}: {value}")