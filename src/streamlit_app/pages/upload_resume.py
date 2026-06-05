import streamlit as st


def show():

    st.header("📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF/DOCX)",
        type=["pdf", "docx"]
    )

    if uploaded_file is not None:
        st.success("Resume uploaded successfully!")

        st.write("File Name:", uploaded_file.name)

        # Placeholder for future processing
        st.info("Resume processing will be added here (RAG pipeline).")