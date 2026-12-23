import os
import ssl
import truststore

from dotenv import load_dotenv
from groq import Groq, DefaultHttpxClient
from groq import APIConnectionError, APIStatusError

# Load API key
load_dotenv(override=True)
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key not found in .env")

# Use Windows trusted certificate store
ssl_context = truststore.SSLContext(
    ssl.PROTOCOL_TLS_CLIENT
)

# Configure secure HTTP connection
http_client = DefaultHttpxClient(
    verify=ssl_context,
    timeout=30.0
)

try:
    with Groq(
        api_key=api_key,
        http_client=http_client,
        max_retries=0
    ) as client:

        print("Connecting to Groq...")

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI tutor."
                },
                {
                    "role": "user",
                    "content": "Explain Python in two simple sentences."
                }
            ]
        )

        print("\nAI Response:")
        print(response.choices[0].message.content)

except APIConnectionError as error:
    print("Connection error:", repr(error.__cause__))

except APIStatusError as error:
    print("Groq API error:", error.status_code)
    print(error.response.text[:1000])