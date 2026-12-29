
from google.genai import types
from src.ai.gemini_provider import get_gemini_client


def transcribe_audio(
    audio_bytes,
    mime_type="audio/wav",
    language="Tamil"
):
    """
    Convert voice recordings into text using Gemini.
    Supports Tamil, English and mixed Tamil-English where possible.
    """

    if not audio_bytes:
        raise ValueError("No voice recording was received.")

    client = get_gemini_client()

    prompt = f"""
    Listen carefully to the user's audio recording.

    Preferred language: {language}

    Instructions:
    - Transcribe the spoken words accurately.
    - Understand Tamil and English.
    - Support mixed Tamil-English (Tanglish) where possible.
    - Keep the original spoken language.
    - Do not translate the speech.
    - Do not answer the question.
    - Return only the transcribed words.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(
                data=audio_bytes,
                mime_type=mime_type
            ),
            prompt
        ]
    )

    if not response.text or not response.text.strip():
        raise RuntimeError(
            "AINA could not understand the voice recording."
        )

    return response.text.strip()
