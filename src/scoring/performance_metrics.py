"""
performance_metrics.py

Purpose:
---------
Calculate interview performance metrics.

Features:
---------
1. Average score
2. Highest score
3. Lowest score
4. Performance percentage

Used In:
---------
Scoring Module
Feedback Module
Dashboard Analytics
"""

from src.utils.logger import get_logger

logger = get_logger(__name__)


class PerformanceMetrics:

    def __init__(self):
        logger.info(
            "PerformanceMetrics Initialized"
        )

    def calculate_metrics(
        self,
        scores
    ):
        """
        Calculate overall performance metrics.
        """

        try:

            if not scores:

                return {
                    "average_score": 0,
                    "highest_score": 0,
                    "lowest_score": 0,
                    "performance_percentage": 0
                }

            average_score = (
                sum(scores) / len(scores)
            )

            highest_score = max(scores)

            lowest_score = min(scores)

            performance_percentage = (
                average_score / 10
            ) * 100

            metrics = {

                "average_score":
                    round(
                        average_score,
                        2
                    ),

                "highest_score":
                    highest_score,

                "lowest_score":
                    lowest_score,

                "performance_percentage":
                    round(
                        performance_percentage,
                        2
                    )
            }

            logger.info(
                "Performance metrics calculated."
            )

            return metrics

        except Exception as e:

            logger.error(
                f"Metric calculation failed: {e}"
            )

            return {}