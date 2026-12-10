"""AI Chatbot built with Streamlit and the Google Gemini API (free tier)."""
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

DEFAULT_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

PERSONAS = {
    "General Assistant": "You are a helpful, concise assistant.",
    "Coding Tutor": (
        "You are a patient coding tutor for engineering students. "
        "Explain step by step and include short code examples."
    ),
    "Interview Coach": (
        "You are a technical interview coach. Ask one question at a time, "
        "wait for the answer, then give feedback and a score out of 10."
    ),
}

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot")
st.caption("Powered by the Google Gemini API (free tier)")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Gemini API key",
        type="password",
        value=os.getenv("GEMINI_API_KEY", ""),
        help="Free key from aistudio.google.com/apikey. It is never stored.",
    )
    model = st.text_input("Model", value=DEFAULT_MODEL)
    persona = st.selectbox("Persona", list(PERSONAS))
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your message..."):
    if not api_key:
        st.warning("Enter your free Gemini API key in the sidebar first.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    client = genai.Client(api_key=api_key)

    # Gemini calls the assistant role "model"
    history = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["content"])],
        )
        for m in st.session_state.messages
    ]

    def stream_reply():
        for chunk in client.models.generate_content_stream(
            model=model,
            contents=history,
            config=types.GenerateContentConfig(system_instruction=PERSONAS[persona]),
        ):
            if chunk.text:
                yield chunk.text

    with st.chat_message("assistant"):
        try:
            reply = st.write_stream(stream_reply())
        except Exception as exc:
            st.error(f"API error: {exc}")
            st.session_state.messages.pop()
            st.stop()

    st.session_state.messages.append({"role": "assistant", "content": reply})
