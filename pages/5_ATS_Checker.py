
import streamlit as st

from src.ats.ats_checker import check_ats

st.title("📊 ATS Compatibility Checker")

resume = st.text_area(
    "Paste your resume content",
    height=250
)

job_description = st.text_area(
    "Paste the job description",
    height=250
)

if st.button("Check Resume Compatibility"):

    if not resume or not job_description:
        st.warning("Provide both resume and job description.")

    else:
        try:
            with st.spinner("Checking compatibility..."):
                result, provider = check_ats(
                    resume,
                    job_description
                )

            st.markdown(result)
            st.caption(f"Provider: {provider}")

        except Exception as error:
            st.error(str(error))
