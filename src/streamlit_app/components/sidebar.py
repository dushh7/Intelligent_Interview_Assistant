"""
sidebar.py

Reusable sidebar component for navigation and settings.
"""

import streamlit as st


class Sidebar:

    @staticmethod
    def render():

        st.sidebar.title("🎯 Interview Assistant")

        st.sidebar.markdown("---")

        st.sidebar.info(
            """
            Upload Resume  
            Generate Questions  
            Practice Interview  
            Analyze Performance  
            Get Learning Recommendations  
            """
        )

        st.sidebar.markdown("---")

        selected_role = st.sidebar.selectbox(
            "Select Job Role",
            [
                "Software Engineer",
                "Data Analyst",
                "Data Scientist",
                "Machine Learning Engineer",
                "Python Developer",
                "AI Engineer"
            ]
        )

        difficulty = st.sidebar.selectbox(
            "Difficulty Level",
            ["Easy", "Medium", "Hard"]
        )

        total_questions = st.sidebar.slider(
            "Number of Questions",
            min_value=5,
            max_value=20,
            value=10
        )

        return {
            "role": selected_role,
            "difficulty": difficulty,
            "total_questions": total_questions
        }