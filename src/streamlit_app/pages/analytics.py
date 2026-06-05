import streamlit as st


def show():

    st.header("📊 Analytics Dashboard")

    st.info("Interview performance analytics will appear here.")

    # Dummy placeholders (until real scoring system is connected)
    st.metric("Overall Score", "85")
    st.metric("Questions Attempted", "10")
    st.metric("Accuracy", "80%")

    st.markdown("---")

    st.write("📈 More advanced analytics (skill gaps, trends) coming soon...")