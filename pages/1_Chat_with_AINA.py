
import streamlit as st

from src.ai.ai_manager import ask_aina
from src.memory.profile_manager import get_profile

st.title("💬 Chat with AINA")

st.caption("Your personal AI career assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input(
    "Talk to AINA in Tamil or English..."
)

if user_input:
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    profile = get_profile()

    context = f"""
    You are AINA AI, a personal career assistant.

    User profile:
    {profile}

    Respond naturally in the same language as the user.
    Support Tamil, English and mixed Tamil-English.

    Never invent user qualifications or experience.

    User message:
    {user_input}
    """

    with st.chat_message("assistant"):
        try:
            with st.spinner("AINA is thinking..."):
                answer, provider = ask_aina(context)

            st.write(answer)
            st.caption(f"AI provider: {provider}")

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"AI connection error: {error}")
