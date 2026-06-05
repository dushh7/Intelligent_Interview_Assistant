import streamlit as st

from src.streamlit_app.components.sidebar import Sidebar

from src.streamlit_app.pages.upload_resume import show as upload_resume_page
from src.streamlit_app.pages.interview_simulator import show as interview_page
from src.streamlit_app.pages.analytics import show as analytics_page

from src.utils.helpers import initialize_session_state


# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Intelligent Interview Preparation Assistant",
    page_icon="🎯",
    layout="wide"
)


# ================= SESSION STATE =================
defaults = initialize_session_state()

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ================= HEADER =================
st.title("🎯 Intelligent Interview Preparation Assistant")

st.markdown(
    """
    Upload Resume → Generate Questions → Mock Interview → Analytics
    """
)

st.markdown("---")


# ================= SIDEBAR =================
settings = Sidebar.render()


# ================= NAVIGATION =================
page = st.sidebar.radio(
    "Navigation",
    ["Upload Resume", "Interview Simulator", "Analytics"]
)

if page == "Upload Resume":
    upload_resume_page()

elif page == "Interview Simulator":
    interview_page()

elif page == "Analytics":
    analytics_page()


st.markdown("---")

st.markdown("Built using Streamlit + RAG + LLM + FAISS")