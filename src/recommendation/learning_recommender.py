"""
learning_recommender.py

Purpose:
---------
Generate personalized learning recommendations
based on interview performance.

Features:
---------
1. Analyze weak skills
2. Recommend learning paths
3. Suggest improvement areas
4. Generate study plans

Used In:
---------
Module 10 - Learning Recommendations
"""

from src.utils.logger import get_logger

logger = get_logger(__name__)


class LearningRecommender:

    def __init__(self):
        logger.info(
            "LearningRecommender Initialized"
        )

    def generate_recommendations(
        self,
        weak_skills
    ):
        """
        Generate recommendations
        based on weak skills.
        """

        recommendations = {}

        learning_map = {

            "python": [
                "Python Basics",
                "OOP Concepts",
                "Data Structures in Python",
                "Advanced Python"
            ],

            "sql": [
                "SQL Fundamentals",
                "Joins",
                "Subqueries",
                "Database Optimization"
            ],

            "machine learning": [
                "Supervised Learning",
                "Unsupervised Learning",
                "Model Evaluation",
                "Scikit-Learn"
            ],

            "deep learning": [
                "Neural Networks",
                "TensorFlow",
                "PyTorch",
                "CNN and RNN"
            ],

            "nlp": [
                "Text Processing",
                "Tokenization",
                "Transformers",
                "LLMs"
            ],

            "rag": [
                "Vector Databases",
                "Embeddings",
                "FAISS",
                "LangChain"
            ],

            "streamlit": [
                "Widgets",
                "Forms",
                "Session State",
                "Deployment"
            ]
        }

        try:

            for skill in weak_skills:

                skill_lower = skill.lower()

                if skill_lower in learning_map:

                    recommendations[skill] = (
                        learning_map[skill_lower]
                    )

            logger.info(
                "Recommendations generated successfully."
            )

            return recommendations

        except Exception as e:

            logger.error(
                f"Recommendation generation failed: {e}"
            )

            return {}