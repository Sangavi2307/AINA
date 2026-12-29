
import streamlit as st

from src.ai.ai_manager import ask_aina
from src.memory.profile_manager import get_profile

st.title("💼 Job Description Analysis")

job_title = st.text_input("Enter job title")

job_description = st.text_area(
    "Paste the job description",
    height=250
)

if st.button("Analyse Job"):

    if not job_title and not job_description:
        st.warning("Enter a job title or description.")

    else:
        profile = get_profile()

        prompt = f"""
        You are AINA AI, a career analysis assistant.

        User career profile:
        {profile}

        Job title:
        {job_title}

        Job description:
        {job_description}

        Analyse:
        1. Required skills
        2. Educational requirements
        3. Experience requirements
        4. Important ATS keywords
        5. Matching skills from the user's profile
        6. Missing skills
        7. Honest improvement suggestions

        Never invent qualifications or experience.
        Give a clear, structured answer.
        """

        try:
            with st.spinner("Analysing job requirements..."):
                result, provider = ask_aina(prompt)

            st.markdown(result)
            st.caption(f"Provider: {provider}")

        except Exception as error:
            st.error(str(error))
