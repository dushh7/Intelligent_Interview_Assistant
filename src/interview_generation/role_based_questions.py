"""
role_based_questions.py

Purpose:
---------
Generate interview questions based on a selected job role.

Supported Roles:
----------------
- Python Developer
- Data Scientist
- AI Engineer
- Machine Learning Engineer
- NLP Engineer
- Data Analyst
- Web Developer
- Software Engineer

Used By:
--------
- Interview Question Generator
- Mock Interview System
"""

from src.utils.logger import get_logger

logger = get_logger(__name__)


class RoleBasedQuestionGenerator:

    def __init__(self):

        self.role_questions = {

            "python developer": [
                "What are Python decorators?",
                "Explain list comprehensions.",
                "What is the difference between deep copy and shallow copy?",
                "Explain generators in Python.",
                "What are Python context managers?"
            ],

            "data scientist": [
                "What is feature engineering?",
                "Explain overfitting and underfitting.",
                "What is cross-validation?",
                "How do you handle missing values?",
                "Explain bias-variance tradeoff."
            ],

            "ai engineer": [
                "What is Retrieval-Augmented Generation (RAG)?",
                "Explain vector databases.",
                "How do embeddings work?",
                "What are Large Language Models?",
                "What is prompt engineering?"
            ],

            "machine learning engineer": [
                "What is supervised learning?",
                "Explain gradient descent.",
                "What is model deployment?",
                "How do you evaluate a model?",
                "Explain ensemble learning."
            ],

            "nlp engineer": [
                "What is tokenization?",
                "Explain stemming and lemmatization.",
                "What are word embeddings?",
                "What is named entity recognition?",
                "Explain transformer architecture."
            ],

            "data analyst": [
                "What is data cleaning?",
                "Explain SQL joins.",
                "What is Power BI?",
                "How do you create dashboards?",
                "What is exploratory data analysis?"
            ],

            "web developer": [
                "What is REST API?",
                "Explain HTTP methods.",
                "What is frontend and backend development?",
                "What is JavaScript?",
                "Explain MVC architecture."
            ],

            "software engineer": [
                "Explain OOP principles.",
                "What are design patterns?",
                "What is multithreading?",
                "Explain software development lifecycle.",
                "What is system design?"
            ]
        }

    def get_questions(self, role: str):
        """
        Return questions for selected role.
        """

        try:

            role = role.lower().strip()

            questions = self.role_questions.get(role)

            if questions:

                logger.info(
                    f"Questions generated for role: {role}"
                )

                return questions

            logger.warning(
                f"Role not found: {role}"
            )

            return [
                "Tell me about yourself.",
                "Why should we hire you?",
                "What are your strengths?",
                "What are your weaknesses?",
                "Where do you see yourself in five years?"
            ]

        except Exception as e:

            logger.error(
                f"Role question generation error: {e}"
            )

            return []

    def get_supported_roles(self):
        """
        Return all available roles.
        """

        return list(self.role_questions.keys())


if __name__ == "__main__":

    generator = RoleBasedQuestionGenerator()

    role = "AI Engineer"

    questions = generator.get_questions(role)

    print(f"\nInterview Questions for {role}\n")

    for index, question in enumerate(
        questions,
        start=1
    ):
        print(f"{index}. {question}")