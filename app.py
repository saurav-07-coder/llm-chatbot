"""AI Chatbot built with Streamlit and the Claude API (Anthropic)."""
import os

import streamlit as st
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.getenv("CLAUDE_MODEL", "claude-haiku-5-5")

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
st.caption(f"Powered by the Claude API · model: {MODEL}")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Anthropic API key",
        type="password",
        value=os.getenv("ANTHROPIC_API_KEY", ""),
        help="Get one at console.anthropic.com. It is never stored.",
    )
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
        st.warning("Enter your API key in the sidebar first.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    client = Anthropic(api_key=api_key)

    def stream_reply():
        with client.messages.stream(
            model=MODEL,
            max_tokens=1024,
            system=PERSONAS[persona],
            messages=st.session_state.messages,
        ) as stream:
            for text in stream.text_stream:
                yield text

    with st.chat_message("assistant"):
        try:
            reply = st.write_stream(stream_reply())
        except Exception as exc:
            st.error(f"API error: {exc}")
            st.session_state.messages.pop()
            st.stop()

    st.session_state.messages.append({"role": "assistant", "content": reply})
