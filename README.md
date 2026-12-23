
# AI Learning Assistant – LLM Chatbot

An AI-powered conversational chatbot built using Python, Groq API, GPT-OSS 20B and Streamlit.

## Features

- Real-time AI-generated responses
- Context-aware conversations
- Session-based conversation memory
- Clear chat functionality
- Download conversation history
- Secure API key management using environment variables
- API error handling
- Automated unit testing using Pytest

## Technology Stack

- Python
- Groq API
- GPT-OSS 20B
- Streamlit
- Pytest
- python-dotenv
- Git and GitHub

## Project Structure

- app.py – Streamlit application
- chatbot_utils.py – Reusable chatbot functions
- test_chatbot_utils.py – Automated tests
- ai_chatbot.py – Terminal chatbot
- requirements.txt – Python dependencies
- .env.example – Environment variable template

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd project-01-chatbot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Add your own Groq API key to `.env`.

## Run the application

```bash
streamlit run app.py
```

## Run automated tests

```bash
pytest -v
```

## Security

Never upload your actual API key or `.env` file to GitHub.
