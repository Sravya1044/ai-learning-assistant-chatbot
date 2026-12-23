import os
import ssl
import truststore

from dotenv import load_dotenv
from groq import Groq, DefaultHttpxClient

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key not found!")

# Configure secure connection
ssl_context = truststore.SSLContext(
    ssl.PROTOCOL_TLS_CLIENT
)

http_client = DefaultHttpxClient(
    verify=ssl_context,
    timeout=30.0
)

# Conversation history
messages = [
    {
        "role": "system",
        "content": (
            "You are a friendly AI learning assistant. "
            "Explain technical concepts in simple language "
            "with practical examples."
        )
    }
]

# Connect to Groq
with Groq(
    api_key=api_key,
    http_client=http_client
) as client:

    print("Welcome to My AI Chatbot!")
    print("Ask me anything. Type 'bye' to exit.")

    while True:

        user_message = input("\nYou: ").strip()

        if not user_message:
            continue

        if user_message.lower() in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Happy learning!")
            break

        # Add user message to history
        messages.append({
            "role": "user",
            "content": user_message
        })

        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=messages
            )

            bot_response = response.choices[0].message.content

            print(f"\nBot: {bot_response}")

            # Save AI response in history
            messages.append({
                "role": "assistant",
                "content": bot_response
            })

        except Exception as error:
            messages.pop()
            print("Something went wrong:", error)