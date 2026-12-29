
from io import BytesIO
from gtts import gTTS


def convert_text_to_speech(text, language="en"):

    if not text or not text.strip():
        raise ValueError("No text provided for voice generation.")

    language_code = (
        "ta" if language.lower().startswith("ta") else "en"
    )

    audio_buffer = BytesIO()

    speech = gTTS(
        text=text,
        lang=language_code,
        slow=False
    )

    speech.write_to_fp(audio_buffer)
    audio_buffer.seek(0)

    return audio_buffer.getvalue()
