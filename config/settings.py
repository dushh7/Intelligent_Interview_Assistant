"""
Global settings for Intelligent Interview Assistant
"""

import os

# -----------------------------
# PROJECT ROOT
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# -----------------------------
# DATA DIRECTORIES
# -----------------------------

DATA_DIR = os.path.join(BASE_DIR, "data")

RESUME_DIR = os.path.join(DATA_DIR, "resumes")
VECTOR_DB_DIR = os.path.join(DATA_DIR, "vector_store")
LOG_DIR = os.path.join(BASE_DIR, "logs")


# Create directories if not exist
os.makedirs(RESUME_DIR, exist_ok=True)
os.makedirs(VECTOR_DB_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)


# -----------------------------
# MODEL CONFIG
# -----------------------------

MODEL_NAME = "llama3"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"


# -----------------------------
# INTERVIEW SETTINGS
# -----------------------------

DEFAULT_QUESTIONS_COUNT = 5
MAX_SCORE = 10


# -----------------------------
# FILE SETTINGS
# -----------------------------

ALLOWED_EXTENSIONS = ["pdf"]
MAX_FILE_SIZE_MB = 10


# -----------------------------
# STREAMLIT SETTINGS
# -----------------------------

APP_TITLE = "Intelligent Interview Preparation Assistant"
APP_ICON = "🤖"


# -----------------------------
# DEBUG MODE
# -----------------------------

DEBUG = True