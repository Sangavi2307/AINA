
from groq import Groq
import streamlit as st


def transcribe_audio(audio_bytes):

    api_key = st.secrets.get("GROQ_API_KEY", "")

    if not api_key:
        raise ValueError("Groq API key is not configured.")

    client = Groq(api_key=api_key)

    result = client.audio.transcriptions.create(
        file=("aina_audio.wav", audio_bytes),
        model="whisper-large-v3",
        response_format="text"
    )

    return result
