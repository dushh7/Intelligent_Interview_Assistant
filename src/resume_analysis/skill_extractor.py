"""
skill_extractor.py

Purpose:
---------
Extract technical skills from resumes.

Features:
---------
1. Skill Detection
2. Skill Categorization
3. Resume Analysis Support

Used In:
---------
Resume Analysis Module
Question Generation Module
"""

import re

from src.utils.logger import get_logger

logger = get_logger(__name__)


class SkillExtractor:

    def __init__(self):

        self.skills_database = [

            "python",
            "java",
            "c",
            "c++",
            "sql",
            "mysql",
            "mongodb",

            "machine learning",
            "deep learning",
            "nlp",
            "computer vision",

            "tensorflow",
            "pytorch",
            "scikit-learn",

            "streamlit",
            "flask",
            "django",

            "langchain",
            "rag",
            "faiss",
            "ollama",

            "aws",
            "azure",
            "docker",
            "git",
            "github",

            "power bi",
            "excel",
            "tableau"
        ]

        logger.info(
            "SkillExtractor Initialized"
        )

    def extract_skills(
        self,
        text: str
    ):
        """
        Extract skills from resume text.
        """

        try:

            text = text.lower()

            found_skills = []

            for skill in self.skills_database:

                if re.search(
                    rf"\b{re.escape(skill)}\b",
                    text
                ):

                    found_skills.append(
                        skill
                    )

            found_skills = list(
                set(found_skills)
            )

            logger.info(
                f"{len(found_skills)} skills extracted."
            )

            return found_skills

        except Exception as e:

            logger.error(
                f"Skill extraction failed: {e}"
            )

            return []