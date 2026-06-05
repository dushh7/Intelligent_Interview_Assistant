"""
difficulty_leveler.py

Purpose:
---------
Manage interview question difficulty levels.

Levels:
1. Easy
2. Medium
3. Hard

Used By:
---------
- Question Generator
- Mock Interview Engine
- Adaptive Interview System
"""

from typing import List


class DifficultyLeveler:
    """
    Handles difficulty-based filtering and question selection.
    """

    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"

    def __init__(self):
        self.supported_levels = [
            self.EASY,
            self.MEDIUM,
            self.HARD
        ]

    def validate_level(self, level: str) -> bool:
        """
        Check whether difficulty level is valid.
        """

        if not level:
            return False

        return level.lower() in self.supported_levels

    def get_level_description(self, level: str) -> str:
        """
        Return description of a difficulty level.
        """

        level = level.lower()

        descriptions = {
            "easy": (
                "Basic concepts, definitions, and introductory questions."
            ),
            "medium": (
                "Intermediate questions requiring practical knowledge and problem solving."
            ),
            "hard": (
                "Advanced technical, analytical, and scenario-based questions."
            )
        }

        return descriptions.get(
            level,
            "Unknown difficulty level."
        )

    def filter_questions(
        self,
        questions: List[dict],
        difficulty: str
    ) -> List[dict]:
        """
        Filter questions by difficulty.

        Expected Question Format:
        {
            "question": "...",
            "difficulty": "easy"
        }
        """

        difficulty = difficulty.lower()

        return [
            q
            for q in questions
            if q.get("difficulty", "").lower() == difficulty
        ]

    def assign_default_difficulty(
        self,
        questions: List[str],
        level: str = "medium"
    ) -> List[dict]:
        """
        Assign same difficulty to all questions.
        """

        level = level.lower()

        result = []

        for question in questions:

            result.append(
                {
                    "question": question,
                    "difficulty": level
                }
            )

        return result

    def get_next_level(self, current_level: str) -> str:
        """
        Increase difficulty level.
        """

        current_level = current_level.lower()

        if current_level == self.EASY:
            return self.MEDIUM

        if current_level == self.MEDIUM:
            return self.HARD

        return self.HARD

    def get_previous_level(self, current_level: str) -> str:
        """
        Decrease difficulty level.
        """

        current_level = current_level.lower()

        if current_level == self.HARD:
            return self.MEDIUM

        if current_level == self.MEDIUM:
            return self.EASY

        return self.EASY


if __name__ == "__main__":

    leveler = DifficultyLeveler()

    sample_questions = [
        {
            "question": "What is Python?",
            "difficulty": "easy"
        },
        {
            "question": "Explain OOP concepts.",
            "difficulty": "medium"
        },
        {
            "question": "Design a scalable RAG architecture.",
            "difficulty": "hard"
        }
    ]

    print("\nEasy Questions:\n")

    easy_questions = leveler.filter_questions(
        sample_questions,
        "easy"
    )

    for q in easy_questions:
        print(q)

    print("\nLevel Description:\n")
    print(
        leveler.get_level_description("hard")
    )