# 🤖 AI Chatbot with Streamlit + Gemini API

A web-based chatbot that streams responses from a large language model (LLM), remembers the conversation, and lets you switch between personas (General Assistant, Coding Tutor, Interview Coach). Runs on the **free tier** of the Google Gemini API.

## Features
- Real-time streaming responses
- Multi-turn conversation memory (full chat history sent each turn)
- Persona selector via system prompts
- Model name editable in the sidebar
- API key kept in `.env` or entered in the sidebar (never committed)
- Error handling for API failures

## Tech stack
Python · Streamlit · Google Gen AI SDK · python-dotenv

## Get a free API key
1. Go to https://aistudio.google.com/apikey and sign in with a Google account.
2. Click **Create API key** and copy it.

## Run locally
```bash
git clone https://github.com/saurav-07-coder/llm-chatbot.git
cd llm-chatbot
pip install -r requirements.txt
streamlit run app.py
```
Paste your key in the sidebar, or copy `.env.example` to `.env` and put it there.

## How it works
1. The user message is added to `st.session_state.messages`.
2. The full history plus a persona system prompt is sent to the LLM API.
3. The reply is streamed token by token into the chat UI and saved to history.

## Ideas to extend
- Upload a PDF and answer questions about it (RAG)
- Save chat history to a file or database
- Add voice input

## License
MIT
