
import streamlit as st

st.title("⚙️ AINA AI Settings")

st.subheader("AI Provider Configuration")

primary = st.selectbox(
    "Primary AI provider",
    ["Gemini", "Groq"]
)

backup = st.checkbox(
    "Enable backup AI provider",
    value=True
)

st.info(
    "API keys must be configured in Streamlit Secrets, "
    "not entered into public GitHub code."
)

st.subheader("Language")

language = st.selectbox(
    "Preferred language",
    ["Automatic", "English", "தமிழ்"]
)

if st.button("Save Settings"):

    st.session_state.primary_provider = primary.lower()
    st.session_state.backup_enabled = backup
    st.session_state.language = language

    st.success("Settings saved for this session.")
