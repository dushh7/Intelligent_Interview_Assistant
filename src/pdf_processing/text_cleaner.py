"""
text_cleaner.py

Purpose:
---------
Clean extracted resume text before analysis.

Features:
---------
1. Remove extra spaces
2. Remove special characters
3. Remove multiple new lines
4. Normalize text
5. Prepare text for NLP processing

Used In:
---------
Module 1 - Resume Parsing
Module 2 - Resume Skill Extraction
Module 3 - Resume Summary Generation
Module 12 - RAG Pipeline
"""

import re

from src.utils.logger import get_logger

logger = get_logger(__name__)


class TextCleaner:

    def __init__(self):
        pass

    def clean_text(
        self,
        text: str
    ):
        """
        Clean extracted resume text.
        """

        try:

            if not text:

                return ""

            # ==========================
            # Remove tabs
            # ==========================

            text = text.replace(
                "\t",
                " "
            )

            # ==========================
            # Remove extra spaces
            # ==========================

            text = re.sub(
                r"\s+",
                " ",
                text
            )

            # ==========================
            # Remove multiple newlines
            # ==========================

            text = re.sub(
                r"\n+",
                "\n",
                text
            )

            # ==========================
            # Remove unwanted symbols
            # ==========================

            text = re.sub(
                r"[^\w\s@.+#:/-]",
                "",
                text
            )

            # ==========================
            # Trim spaces
            # ==========================

            text = text.strip()

            logger.info(
                "Text cleaned successfully."
            )

            return text

        except Exception as e:

            logger.error(
                f"Text cleaning failed: {e}"
            )

            return ""


if __name__ == "__main__":

    sample_text = """

    Python      Developer

    Email: test@gmail.com

    Skills:
    Python, NLP, AI, Machine Learning !!!

    """

    cleaner = TextCleaner()

    cleaned_text = cleaner.clean_text(
        sample_text
    )

    print("\nCleaned Text:\n")
    print(cleaned_text)