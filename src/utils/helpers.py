import streamlit as st


def initialize_session_state():

    defaults = {
        "resume_uploaded": False,
        "questions": [],
        "answers": [],
        "score": 0,
        "current_role": None,
        "difficulty": "Medium"
    }

    return defaults


def set_session_value(key, value):
    st.session_state[key] = value


def get_session_value(key, default=None):
    return st.session_state.get(key, default)