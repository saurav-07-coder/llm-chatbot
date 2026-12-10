# 🤖 AI Chatbot with Streamlit + Claude API

A web-based chatbot that streams responses from a large language model (LLM), remembers the conversation, and lets you switch between personas (General Assistant, Coding Tutor, Interview Coach).

## Features
- Real-time streaming responses
- Multi-turn conversation memory (full chat history sent each turn)
- Persona selector via system prompts
- API key kept in `.env` or entered in the sidebar (never committed)
- Error handling for API failures

## Tech stack
Python · Streamlit · Anthropic Python SDK · python-dotenv

## Run locally
```bash
git clone https://github.com/saurav-07-coder/llm-chatbot.git
cd llm-chatbot
python -m venv venv
venv\Scripts\activate          # Windows  (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         # Mac/Linux: cp .env.example .env
# open .env and paste your API key
streamlit run app.py
```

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
