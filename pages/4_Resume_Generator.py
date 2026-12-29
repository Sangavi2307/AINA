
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

# --------------------------------------------------
# 1. SESSION STATE
# --------------------------------------------------

defaults = {
    "current_resume_id": None,
    "resume_draft": "",
    "resume_approved": False,
    "resume_job_title": "",
    "resume_job_description": "",
    "resume_editor": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# 2. TARGET JOB INFORMATION
# --------------------------------------------------

st.subheader("1. Target Job")

job_title = st.text_input(
    "Job title",
    placeholder="Example: AI Application Developer"
)

job_description = st.text_area(
    "Paste job description",
    height=180
)


# --------------------------------------------------
# 3. GENERATE RESUME
# --------------------------------------------------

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

            # Store the new resume
            st.session_state.resume_draft = resume
            st.session_state["resume_editor"] = resume

            st.session_state.current_resume_id = None
            st.session_state.resume_approved = False

            st.session_state.resume_job_title = job_title
            st.session_state.resume_job_description = job_description

            st.success(f"Resume generated using {provider}!")

            st.rerun()

        except Exception as error:
            st.error(f"Resume generation error: {error}")


# --------------------------------------------------
# 4. PREVIEW AND EDIT RESUME
# --------------------------------------------------

if st.session_state.resume_draft:

    st.divider()
    st.subheader("2. Preview and Edit")

    edited_resume = st.text_area(
        "Edit your complete resume",
        height=500,
        key="resume_editor",
        disabled=st.session_state.resume_approved
    )

    st.caption(
        "You can manually change any part of your draft resume."
    )

    # Save manual edits
    if not st.session_state.resume_approved:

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


    # --------------------------------------------------
    # 5. SAVE AS DRAFT
    # --------------------------------------------------

    if (
        st.session_state.current_resume_id is None
        and not st.session_state.resume_approved
    ):

        if st.button("Save as Draft"):

            try:
                resume_id = save_resume(
                    st.session_state.resume_job_title,
                    st.session_state.resume_job_description,
                    st.session_state.resume_draft
                )

                st.session_state.current_resume_id = resume_id

                st.success("Draft saved successfully.")
                st.rerun()

            except Exception as error:
                st.error(f"Could not save draft: {error}")


    # --------------------------------------------------
    # 6. AINA-ASSISTED RESUME EDITING
    # --------------------------------------------------

    if not st.session_state.resume_approved:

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
You are AINA AI, a personal resume assistant.

Improve the resume according to the user's request.

Current resume:
{st.session_state.resume_draft}

User's requested changes:
{edit_instruction}

Rules:
- Never invent qualifications or experience.
- Never add skills the candidate does not have.
- Preserve accurate personal information.
- Keep the resume professional and ATS-friendly.
- Return the complete revised resume.
"""

                        with st.spinner("AINA is improving your resume..."):
                            improved, provider = ask_aina(prompt)

                        if not improved or not improved.strip():
                            raise ValueError("AINA returned an empty resume.")

                        # Update both the draft and editor
                        st.session_state.resume_draft = improved
                        st.session_state["resume_editor"] = improved

                        # Update saved draft if it already exists
                        if st.session_state.current_resume_id:

                            update_resume(
                                st.session_state.current_resume_id,
                                improved
                            )

                        st.success(f"Resume improved using {provider}.")
                        st.rerun()

                    except Exception as error:
                        st.error(f"Editing error: {error}")


    # --------------------------------------------------
    # 7. FINAL APPROVAL
    # --------------------------------------------------

    st.divider()
    st.subheader("3. Final Approval")

    if not st.session_state.resume_approved:

        st.warning(
            "Please review your resume carefully. "
            "AINA will not approve it automatically."
        )

        if st.session_state.current_resume_id:

            confirm_approval = st.checkbox(
                "I have reviewed this resume and approve the final version.",
                key="confirm_resume_approval"
            )

            if st.button("Approve Final Resume", type="primary"):

                if confirm_approval:

                    try:
                        # Save the latest editor content first
                        final_resume = st.session_state["resume_editor"]

                        if not final_resume.strip():
                            st.error("Resume cannot be empty.")

                        else:
                            update_resume(
                                st.session_state.current_resume_id,
                                final_resume
                            )

                            approve_resume(
                                st.session_state.current_resume_id
                            )

                            st.session_state.resume_draft = final_resume
                            st.session_state.resume_approved = True

                            st.success("Your resume has been approved!")
                            st.rerun()

                    except Exception as error:
                        st.error(f"Approval error: {error}")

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

        else:
            st.error("Approved resume record could not be found.")
