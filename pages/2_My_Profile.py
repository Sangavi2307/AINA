
import streamlit as st

from src.memory.profile_manager import (
    save_profile,
    get_profile
)

st.title("👤 My Career Profile")

profile = get_profile()

with st.form("profile_form"):

    full_name = st.text_input(
        "Full name",
        value=profile.get("full_name", "")
    )

    email = st.text_input(
        "Email",
        value=profile.get("email", "")
    )

    phone = st.text_input(
        "Phone",
        value=profile.get("phone", "")
    )

    location = st.text_input(
        "Location",
        value=profile.get("location", "")
    )

    education = st.text_area(
        "Education",
        value=profile.get("education", "")
    )

    skills = st.text_area(
        "Technical skills",
        value=profile.get("skills", "")
    )

    projects = st.text_area(
        "Projects",
        value=profile.get("projects", "")
    )

    experience = st.text_area(
        "Internship / Experience",
        value=profile.get("experience", "")
    )

    certifications = st.text_area(
        "Certifications",
        value=profile.get("certifications", "")
    )

    career_interests = st.text_area(
        "Career interests",
        value=profile.get("career_interests", "")
    )

    summary = st.text_area(
        "Professional summary",
        value=profile.get("summary", "")
    )

    submitted = st.form_submit_button(
        "Save My Profile"
    )

    if submitted:
        save_profile({
            "full_name": full_name,
            "email": email,
            "phone": phone,
            "location": location,
            "education": education,
            "skills": skills,
            "projects": projects,
            "experience": experience,
            "certifications": certifications,
            "career_interests": career_interests,
            "summary": summary
        })

        st.success("Your career profile has been saved!")
