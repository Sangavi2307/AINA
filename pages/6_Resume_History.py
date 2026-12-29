
import streamlit as st

from src.database.db_manager import get_resume_history

st.title("📚 Resume History")

history = get_resume_history()

if not history:
    st.info("You haven't generated any resumes yet.")

else:
    for item in history:

        with st.expander(
            f"{item['job_title']} — {item['created_at']}"
        ):

            st.write(item["resume_content"])

            st.download_button(
                "Download this resume",
                data=item["resume_content"],
                file_name="AINA_Resume.txt",
                mime="text/plain",
                key=f"download_{item['id']}"
            )
