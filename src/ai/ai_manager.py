
import streamlit as st

from src.ai.gemini_provider import ask_gemini
from src.ai.groq_provider import ask_groq


def ask_aina(prompt):

    primary = st.secrets.get(
        "PRIMARY_PROVIDER", "gemini"
    ).lower()

    backup_enabled = st.secrets.get(
        "ENABLE_BACKUP", True
    )

    if primary == "groq":
        try:
            return ask_groq(prompt), "Groq"

        except Exception as error:
            if not backup_enabled:
                raise error

            return ask_gemini(prompt), "Gemini"

    else:
        try:
            return ask_gemini(prompt), "Gemini"

        except Exception as error:
            if not backup_enabled:
                raise error

            return ask_groq(prompt), "Groq"
