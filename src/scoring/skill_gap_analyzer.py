"""
skill_gap_analyzer.py

Purpose:
---------
Identify weak skills from interview scores.

Features:
---------
1. Skill gap detection
2. Weak skill identification
3. Improvement suggestions

Used In:
---------
Learning Recommendation Module
Performance Analysis
"""

from src.utils.logger import get_logger

logger = get_logger(__name__)


class SkillGapAnalyzer:

    def __init__(self):
        logger.info(
            "SkillGapAnalyzer Initialized"
        )

    def analyze_skill_gaps(
        self,
        skill_scores
    ):
        """
        Identify weak skills.

        Example:
        --------
        {
            "Python": 8,
            "SQL": 4,
            "Machine Learning": 5
        }
        """

        try:

            weak_skills = []

            for skill, score in skill_scores.items():

                if score < 6:

                    weak_skills.append(
                        skill
                    )

            logger.info(
                f"{len(weak_skills)} weak skills found."
            )

            return weak_skills

        except Exception as e:

            logger.error(
                f"Skill gap analysis failed: {e}"
            )

            return []

    def generate_gap_report(
        self,
        skill_scores
    ):
        """
        Generate complete gap report.
        """

        weak_skills = (
            self.analyze_skill_gaps(
                skill_scores
            )
        )

        report = {

            "weak_skills":
                weak_skills,

            "total_weak_skills":
                len(weak_skills),

            "improvement_required":
                len(weak_skills) > 0
        }

        return report