import streamlit as st

from src.interview_generation.question_generator import QuestionGenerator
from src.mock_interview.interview_engine import InterviewEngine
from src.mock_interview.answer_evaluator import AnswerEvaluator
from src.mock_interview.feedback_generator import FeedbackGenerator


def show():

    st.header("🧠 Interview Simulator")

    st.info("AI Mock Interview System")

    # Example UI flow (safe placeholder)

    role = st.selectbox(
        "Select Role",
        ["Software Engineer", "Data Analyst", "AI Engineer"]
    )

    if st.button("Start Interview"):

        st.success("Interview Started!")

        # Dummy placeholders (until LLM integrated)
        st.write("Generating questions for:", role)

        questions = [
            "Tell me about yourself",
            "Explain your project",
            "What are your strengths?"
        ]

        for i, q in enumerate(questions):
            st.write(f"Q{i+1}: {q}")