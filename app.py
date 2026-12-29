
import streamlit as st

from src.database.db_manager import initialize_database

st.set_page_config(
    page_title="AINA AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

st.title("🤖 AINA AI")
st.subheader("Your Personal AI Resume & Career Assistant")

st.markdown("""
Welcome to AINA AI!

Your personal assistant for:

- AI-powered career conversations
- Tamil and English communication
- Personal career profile management
- Job description analysis
- ATS-friendly resume creation
- Resume compatibility checking
- Voice assistance
""")

st.divider()

st.markdown("### Start using AINA AI")

st.info(
    "Select a feature from the sidebar to get started."
)

st.markdown("""
**AINA AI is designed for your personal use.**

Your career profile and resume history will be stored
in the application's database.
""")
