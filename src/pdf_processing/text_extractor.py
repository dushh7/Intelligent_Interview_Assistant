"""
text_extractor.py

Purpose:
---------
Extract text from PDF resumes using pdfplumber.

Features:
---------
1. Read PDF files
2. Extract text from all pages
3. Handle multi-page resumes
4. Error handling
5. Logging support

Used In:
---------
Module 1 - Resume Parsing
Module 2 - Resume Skill Extraction
Module 3 - Resume Summary Generation
"""

import pdfplumber

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ResumeTextExtractor:
    """
    Extract text from uploaded resume PDFs.
    """

    def __init__(self):
        logger.info(
            "ResumeTextExtractor Initialized"
        )

    def extract_text(
        self,
        pdf_path: str
    ) -> str:
        """
        Extract text from PDF.

        Parameters
        ----------
        pdf_path : str
            Path to PDF file.

        Returns
        -------
        str
            Extracted text.
        """

        try:

            full_text = ""

            with pdfplumber.open(
                pdf_path
            ) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        full_text += (
                            page_text + "\n"
                        )

            logger.info(
                f"Text extracted successfully from: {pdf_path}"
            )

            return full_text

        except Exception as e:

            logger.error(
                f"Text extraction failed: {e}"
            )

            raise Exception(
                f"Unable to extract text from PDF: {e}"
            )


if __name__ == "__main__":

    pdf_file = "sample_resume.pdf"

    extractor = ResumeTextExtractor()

    try:

        text = extractor.extract_text(
            pdf_file
        )

        print("\nExtracted Text:\n")
        print(text[:2000])

    except Exception as error:

        print(
            f"Error: {error}"
        )