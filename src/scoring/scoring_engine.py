"""
scoring_engine.py

Purpose:
---------
Generate interview scores.

Scoring Range:
--------------
0 - 10

Used In:
---------
Answer Evaluation
Interview Engine
Performance Analytics
"""

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ScoringEngine:

    def __init__(self):
        logger.info(
            "ScoringEngine Initialized"
        )

    def score_answer(
        self,
        answer
    ):
        """
        Simple answer scoring logic.
        """

        try:

            if not answer:

                return 0

            word_count = len(
                answer.split()
            )

            if word_count < 10:

                score = 3

            elif word_count < 30:

                score = 5

            elif word_count < 60:

                score = 7

            elif word_count < 100:

                score = 8

            else:

                score = 10

            logger.info(
                f"Answer scored: {score}"
            )

            return score

        except Exception as e:

            logger.error(
                f"Scoring failed: {e}"
            )

            return 0

    def calculate_total_score(
        self,
        scores
    ):
        """
        Calculate total score.
        """

        try:

            total = sum(scores)

            return total

        except Exception as e:

            logger.error(
                f"Total score calculation failed: {e}"
            )

            return 0