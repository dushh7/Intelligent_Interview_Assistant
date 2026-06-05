"""
resume_summarizer.py

Purpose:
---------
Generate a structured summary of a resume.

Features:
---------
1. Skills Summary
2. Experience Summary
3. Resume Overview

Used In:
---------
Resume Analysis Module
Interview Question Generation
"""

from src.resume_analysis.skill_extractor import (
    SkillExtractor
)

from src.resume_analysis.experience_parser import (
    ExperienceParser
)

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ResumeSummarizer:

    def __init__(self):

        self.skill_extractor = (
            SkillExtractor()
        )

        self.experience_parser = (
            ExperienceParser()
        )

        logger.info(
            "ResumeSummarizer Initialized"
        )

    def summarize_resume(
        self,
        text: str
    ):
        """
        Generate resume summary.
        """

        try:

            skills = (
                self.skill_extractor.extract_skills(
                    text
                )
            )

            experience = (
                self.experience_parser.extract_experience(
                    text
                )
            )

            summary = {

                "total_skills":
                    len(skills),

                "skills":
                    skills,

                "experience_years":
                    experience,

                "candidate_profile":
                    (
                        f"Candidate possesses "
                        f"{len(skills)} identified skills "
                        f"with approximately "
                        f"{experience} years of experience."
                    )
            }

            logger.info(
                "Resume summary generated."
            )

            return summary

        except Exception as e:

            logger.error(
                f"Resume summarization failed: {e}"
            )

            return {}