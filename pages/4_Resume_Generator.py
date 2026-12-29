
import streamlit as st

from src.resume.resume_generator import generate_resume
from src.database.db_manager import save_resume

st.title("📄 AI Resume Generator")

job_title = st.text_input("Target job title")

job_description = st.text_area(
    "Paste job description",
    height=200
)

if st.button("Generate My Resume"):

    if not job_title:
        st.warning("Enter a job title.")

    else:
        try:
            with st.spinner("Creating your resume..."):
                resume, provider = generate_resume(
                    job_title,
                    job_description
                )

            st.session_state.generated_resume = resume

            save_resume(
                job_title,
                job_description,
                resume
            )

            st.success("Resume generated!")
            st.caption(f"AI provider: {provider}")

        except Exception as error:
            st.error(str(error))

if "generated_resume" in st.session_state:

    st.subheader("Your Generated Resume")

    edited_resume = st.text_area(
        "Edit your resume",
        value=st.session_state.generated_resume,
        height=450
    )

    st.session_state.generated_resume = edited_resume

    st.download_button(
        "Download Resume as TXT",
        data=edited_resume,
        file_name="AINA_Resume.txt",
        mime="text/plain"
    )
