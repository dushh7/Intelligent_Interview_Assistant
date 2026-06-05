import logging
import os

from config.model_config import LOG_LEVEL, LOG_FORMAT


def setup_logging(log_file: str = "logs/app.log"):
    """
    Configure global logging for the project.
    """

    try:
        # Create logs directory if not exists
        os.makedirs(os.path.dirname(log_file), exist_ok=True)

        # Logging configuration
        logging.basicConfig(
            level=getattr(logging, LOG_LEVEL),
            format=LOG_FORMAT,
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )

        logging.info("Logging system initialized successfully")

    except Exception as e:
        print(f"Logging setup failed: {e}")


def get_logger(name: str):
    """
    Return logger instance for a module.
    """

    return logging.getLogger(name)