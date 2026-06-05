"""
question_generator.py

Purpose:
---------
Generate interview questions from extracted resume text.

Features:
---------
1. Resume-based question generation
2. Skill-based question generation
3. Project-based question generation
4. Experience-based question generation
5. Fallback generic questions

Used In:
---------
Module 4 - Interview Question Generator
"""

import re

from src.utils.logger import get_logger

logger = get_logger(__name__)


class QuestionGenerator:

    def __init__(self):
        pass

    def generate_questions(self, resume_text: str):
        """
        Generate interview questions from resume.
        """

        try:

            questions = []

            text = resume_text.lower()

            # ==========================
            # Python
            # ==========================

            if "python" in text:

                questions.extend([
                    "Explain Python decorators.",
                    "What is the difference between list and tuple?",
                    "Explain generators in Python.",
                    "What are context managers?",
                    "How does exception handling work in Python?"
                ])

            # ==========================
            # Machine Learning
            # ==========================

            if "machine learning" in text:

                questions.extend([
                    "What is overfitting?",
                    "Explain bias-variance tradeoff.",
                    "What is cross-validation?",
                    "Difference between classification and regression?",
                    "Explain Random Forest."
                ])

            # ==========================
            # Deep Learning
            # ==========================

            if "deep learning" in text:

                questions.extend([
                    "What is backpropagation?",
                    "Explain CNN architecture.",
                    "Explain RNN and LSTM.",
                    "What is dropout?",
                    "Difference between CNN and ANN?"
                ])

            # ==========================
            # NLP
            # ==========================

            if "nlp" in text or "natural language processing" in text:

                questions.extend([
                    "What is tokenization?",
                    "Explain stemming and lemmatization.",
                    "What are word embeddings?",
                    "Explain Named Entity Recognition.",
                    "What are transformers?"
                ])

            # ==========================
            # AI / LLM
            # ==========================

            if "llm" in text or "large language model" in text:

                questions.extend([
                    "What is an LLM?",
                    "How does a transformer work?",
                    "Explain attention mechanism.",
                    "What is prompt engineering?",
                    "What are hallucinations in LLMs?"
                ])

            # ==========================
            # RAG
            # ==========================

            if "rag" in text:

                questions.extend([
                    "What is Retrieval-Augmented Generation?",
                    "Why is RAG used?",
                    "Explain vector databases.",
                    "What are embeddings?",
                    "How does FAISS work?"
                ])

            # ==========================
            # Streamlit
            # ==========================

            if "streamlit" in text:

                questions.extend([
                    "Why use Streamlit?",
                    "What is session state?",
                    "How do file uploads work in Streamlit?",
                    "Explain Streamlit architecture.",
                    "How do you deploy Streamlit apps?"
                ])

            # ==========================
            # SQL
            # ==========================

            if "sql" in text:

                questions.extend([
                    "What are SQL joins?",
                    "Difference between WHERE and HAVING?",
                    "What is normalization?",
                    "Explain primary key and foreign key.",
                    "What are indexes?"
                ])

            # ==========================
            # Projects
            # ==========================

            project_keywords = [
                "project",
                "developed",
                "built",
                "implemented",
                "created"
            ]

            for keyword in project_keywords:

                if keyword in text:

                    questions.extend([
                        "Explain one of your projects.",
                        "What challenges did you face?",
                        "How did you solve those challenges?",
                        "What technologies were used?",
                        "What improvements would you make?"
                    ])

                    break

            # ==========================
            # Experience
            # ==========================

            experience_pattern = r"(\d+)\s+year"

            if re.search(experience_pattern, text):

                questions.extend([
                    "Tell me about your professional experience.",
                    "What was your biggest achievement?",
                    "Describe a difficult problem you solved.",
                    "How do you manage deadlines?",
                    "How do you work in teams?"
                ])

            # ==========================
            # Fallback Questions
            # ==========================

            if len(questions) == 0:

                questions.extend([
                    "Tell me about yourself.",
                    "What are your strengths?",
                    "What are your weaknesses?",
                    "Why should we hire you?",
                    "Where do you see yourself in five years?"
                ])

            logger.info(
                f"{len(questions)} interview questions generated."
            )

            return questions

        except Exception as e:

            logger.error(
                f"Question generation failed: {e}"
            )

            return []


if __name__ == "__main__":

    sample_resume = """
    Python
    Machine Learning
    NLP
    Streamlit
    SQL
    RAG
    """

    generator = QuestionGenerator()

    questions = generator.generate_questions(
        sample_resume
    )

    print("\nGenerated Questions:\n")

    for i, q in enumerate(
        questions,
        start=1
    ):
        print(f"{i}. {q}")