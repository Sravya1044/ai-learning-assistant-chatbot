
import os
import ssl
import truststore
import streamlit as st

from dotenv import load_dotenv

from groq import (
    Groq,
    DefaultHttpxClient,
    APITimeoutError,
    APIConnectionError,
    AuthenticationError,
    PermissionDeniedError,
    RateLimitError,
    APIStatusError
)

from chatbot_utils import (
    create_initial_messages,
    add_chat_message,
    get_visible_messages,
    format_chat_history
)


# ---------------------------------
# 1. Configure Streamlit page
# ---------------------------------

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My AI Learning Assistant")
st.caption("Powered by Python, Groq and GPT-OSS 20B")


# ---------------------------------
# 2. Load API key
# ---------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()


# ---------------------------------
# 3. Create secure Groq client
# ---------------------------------

@st.cache_resource
def create_client(key):

    ssl_context = truststore.SSLContext(
        ssl.PROTOCOL_TLS_CLIENT
    )

    http_client = DefaultHttpxClient(
        verify=ssl_context,
        timeout=30.0
    )

    return Groq(
        api_key=key,
        http_client=http_client,
        max_retries=0
    )


client = create_client(api_key)


# ---------------------------------
# 4. Initialize conversation history
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = create_initial_messages()


# ---------------------------------
# 5. Clear chat button
# ---------------------------------

if st.sidebar.button("Clear Chat"):

    st.session_state.messages = create_initial_messages()

    st.rerun()


# ---------------------------------
# 6. Download conversation history
# ---------------------------------

chat_messages = get_visible_messages(
    st.session_state.messages
)

chat_text = format_chat_history(
    st.session_state.messages
)

st.sidebar.download_button(
    label="Download Chat",
    data=chat_text,
    file_name="chat_history.md",
    mime="text/markdown",
    disabled=not chat_messages
)


# ---------------------------------
# 7. Display previous messages
# ---------------------------------

for message in get_visible_messages(
    st.session_state.messages
):

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------------------------
# 8. Accept user input
# ---------------------------------

user_input = st.chat_input("Ask me anything...")


if user_input and user_input.strip():

    user_message = user_input.strip()

    # Store user message
    add_chat_message(
        st.session_state.messages,
        "user",
        user_message
    )

    with st.chat_message("user"):
        st.markdown(user_message)


    # ---------------------------------
    # 9. Generate AI response
    # ---------------------------------

    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=st.session_state.messages
                )

                bot_response = (
                    response.choices[0].message.content
                )

                if not bot_response:
                    raise ValueError("AI returned an empty response.")

                # Store assistant response
                add_chat_message(
                    st.session_state.messages,
                    "assistant",
                    bot_response
                )

                st.markdown(bot_response)


            # ---------------------------------
            # 10. Handle API errors
            # ---------------------------------

            except APITimeoutError:

                st.warning(
                    "AI response timed out. Please try again."
                )

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except APIConnectionError:

                st.error(
                    "Unable to connect to the AI service. "
                    "Please check your internet connection."
                )

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except AuthenticationError:

                st.error(
                    "Invalid API key. Please check your Groq credentials."
                )

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except PermissionDeniedError:

                st.error(
                    "API permission denied. Check your model access."
                )

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except RateLimitError:

                st.warning(
                    "API usage limit reached. Please try again later."
                )

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except APIStatusError as error:

                st.error(
                    f"Groq API returned HTTP {error.status_code}."
                )

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except ValueError as error:

                st.error(str(error))

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()


            except Exception as error:

                st.error(
                    "An unexpected error occurred. "
                    "Please try again."
                )

                print("Unexpected application error:", repr(error))

                if st.session_state.messages[-1]["role"] == "user":
                    st.session_state.messages.pop()
