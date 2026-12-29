
from groq import Groq
import streamlit as st


def ask_groq(prompt):
    api_key = st.secrets.get("GROQ_API_KEY", "")

    if not api_key:
        raise ValueError("Groq API key is not configured.")

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are AINA AI, a helpful personal "
                    "career and resume assistant. "
                    "Respond in the user's language."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content
