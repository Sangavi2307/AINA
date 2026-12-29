
import streamlit as st

from src.resume.resume_generator import generate_resume
from src.resume.docx_export import create_docx
from src.database.db_manager import (
    save_resume,
    update_resume,
    approve_resume,
    get_resume_by_id
)

st.title("📄 AINA AI Resume Generator")
st.caption("Generate, edit, review and approve your resume.")

# Session state
if "current_resume_id" not in st.session_state:
    st.session_state.current_resume_id = None

if "resume_draft" not in st.session_state:
    st.session_state.resume_draft = ""

if "resume_approved" not in st.session_state:
    st.session_state.resume_approved = False


# Job information
st.subheader("1. Target Job")

job_title = st.text_input(
    "Job title",
    placeholder="Example: AI Application Developer"
)

job_description = st.text_area(
    "Paste job description",
    height=180
)


# Generate
if st.button("Generate My Resume", type="primary"):

    if not job_title.strip() or not job_description.strip():
        st.warning("Please enter the job title and description.")

    else:
        try:
            with st.spinner("AINA is preparing your resume..."):

                resume, provider = generate_resume(
                    job_title,
                    job_description
                )

            st.session_state.resume_draft = resume
            st.session_state.current_resume_id = None
            st.session_state.resume_approved = False
            st.session_state.resume_job_title = job_title
            st.session_state.resume_job_description = job_description

            st.success(f"Resume generated using {provider}!")

        except Exception as error:
            st.error(f"Resume generation error: {error}")


# Preview and editing
if st.session_state.resume_draft:

    st.divider()
    st.subheader("2. Preview and Edit")

    edited_resume = st.text_area(
        "Edit your complete resume",
        value=st.session_state.resume_draft,
        height=500,
        key="resume_editor"
    )

    st.caption(
        "You can manually change any part of the resume."
    )

    if st.button("Save My Edits"):

        if not edited_resume.strip():
            st.warning("Resume cannot be empty.")

        else:
            st.session_state.resume_draft = edited_resume

            if st.session_state.current_resume_id:

                update_resume(
                    st.session_state.current_resume_id,
                    edited_resume
                )

            st.success("Your edits have been saved.")

    # Save draft
    if st.session_state.current_resume_id is None:

        if st.button("Save as Draft"):

            resume_id = save_resume(
                st.session_state.resume_job_title,
                st.session_state.resume_job_description,
                st.session_state.resume_draft
            )

            st.session_state.current_resume_id = resume_id

            st.success("Draft saved. Review it before approval.")
            st.rerun()

    # AINA-assisted editing
    with st.expander("Ask AINA to improve a section"):

        edit_instruction = st.text_area(
            "What should AINA change?",
            placeholder="Example: Improve my professional summary."
        )

        if st.button("Improve with AINA"):

            if not edit_instruction.strip():
                st.warning("Please describe the changes.")

            else:
                try:
                    from src.ai.ai_manager import ask_aina

                    prompt = f"""
                    Improve this resume according to the user's request.

                    Current resume:
                    {st.session_state.resume_draft}

                    User's requested changes:
                    {edit_instruction}

                    Rules:
                    - Never invent qualifications or experience.
                    - Preserve accurate personal information.
                    - Return the complete revised resume.
                    """

                    with st.spinner("AINA is editing..."):
                        improved, provider = ask_aina(prompt)

                    st.session_state.resume_draft = improved

                    if st.session_state.current_resume_id:
                        update_resume(
                            st.session_state.current_resume_id,
                            improved
                        )

                    st.success(f"Updated using {provider}.")
                    st.rerun()

                except Exception as error:
                    st.error(f"Editing error: {error}")


    # Approval
    st.divider()
    st.subheader("3. Final Approval")

    if not st.session_state.resume_approved:

        st.warning(
            "Review all details carefully. "
            "AINA will not finalize your resume without approval."
        )

        if st.session_state.current_resume_id:

            confirm_approval = st.checkbox(
                "I have reviewed this resume and approve the final version."
            )

            if st.button("Approve Final Resume", type="primary"):

                if confirm_approval:

                    approve_resume(
                        st.session_state.current_resume_id
                    )

                    st.session_state.resume_approved = True

                    st.success("Your resume has been approved!")
                    st.rerun()

                else:
                    st.warning("Please confirm your approval first.")

        else:
            st.info("Save your draft before approving it.")

    else:
        st.success("This resume has been approved.")

        resume_record = get_resume_by_id(
            st.session_state.current_resume_id
        )

        if resume_record and resume_record["status"] == "Approved":

            word_file = create_docx(
                resume_record["resume_content"]
            )

            st.download_button(
                "Download Approved Word Resume",
                data=word_file,
                file_name="AINA_Approved_Resume.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )
