"""
logger.py

Purpose:
---------
Centralized logger for the project.
"""

import logging
import os

LOG_DIR = "logs"

os.makedirs(
    LOG_DIR,
    exist_ok=True
)


def get_logger(
    name
):
    """
    Create and return logger.
    """

    logger = logging.getLogger(
        name
    )

    if logger.handlers:
        return logger

    logger.setLevel(
        logging.INFO
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    file_handler = logging.FileHandler(
        os.path.join(
            LOG_DIR,
            "project.log"
        )
    )

    file_handler.setFormatter(
        formatter
    )

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        file_handler
    )

    logger.addHandler(
        console_handler
    )

    return logger