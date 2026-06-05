"""
pdf_loader.py

Purpose:
---------
Load and save uploaded PDF resumes.

Features:
---------
1. Save uploaded PDF file
2. Validate PDF format
3. Return saved file path
4. Error handling
5. Logging support

Used In:
---------
Module 1 - Resume Upload & Parsing
"""

import os

from src.utils.logger import get_logger

logger = get_logger(__name__)


class PDFLoader:

    def __init__(
        self,
        upload_dir="data/resumes"
    ):
        """
        Initialize PDF Loader.
        """

        self.upload_dir = upload_dir

        os.makedirs(
            self.upload_dir,
            exist_ok=True
        )

    def save_uploaded_file(
        self,
        uploaded_file
    ):
        """
        Save uploaded PDF file.
        """

        try:

            if uploaded_file is None:

                raise ValueError(
                    "No file uploaded."
                )

            if not uploaded_file.name.lower().endswith(
                ".pdf"
            ):
                raise ValueError(
                    "Only PDF files are allowed."
                )

            file_path = os.path.join(
                self.upload_dir,
                uploaded_file.name
            )

            with open(
                file_path,
                "wb"
            ) as file:

                file.write(
                    uploaded_file.getbuffer()
                )

            logger.info(
                f"Resume saved successfully: {file_path}"
            )

            return file_path

        except Exception as e:

            logger.error(
                f"PDF save failed: {e}"
            )

            raise e

    def validate_pdf(
        self,
        file_path
    ):
        """
        Validate PDF file existence.
        """

        try:

            if not os.path.exists(file_path):

                raise FileNotFoundError(
                    f"PDF not found: {file_path}"
                )

            return True

        except Exception as e:

            logger.error(
                f"PDF validation failed: {e}"
            )

            return False


if __name__ == "__main__":

    print(
        "PDF Loader Module Ready"
    )