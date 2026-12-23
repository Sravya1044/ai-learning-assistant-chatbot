SYSTEM_PROMPT = (
    "You are a friendly AI learning assistant. "
    "Explain technical concepts in simple language."
)


def create_initial_messages():
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]


def add_chat_message(messages, role, content):

    if role not in ["user", "assistant"]:
        raise ValueError("Invalid message role")

    if not isinstance(content, str) or not content.strip():
        raise ValueError("Message cannot be empty")

    messages.append({
        "role": role,
        "content": content.strip()
    })

    return messages


def get_visible_messages(messages):
    return [
        message for message in messages
        if message["role"] in ["user", "assistant"]
    ]


def format_chat_history(messages):

    visible_messages = get_visible_messages(messages)

    return "\n\n".join(
        f"**{message['role'].title()}:**\n{message['content']}"
        for message in visible_messages
    )