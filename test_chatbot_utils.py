import pytest

from chatbot_utils import (
    create_initial_messages,
    add_chat_message,
    get_visible_messages,
    format_chat_history
)


def test_initial_messages():
    messages = create_initial_messages()

    assert messages[0]["role"] == "system"


def test_add_user_message():
    messages = create_initial_messages()

    add_chat_message(messages, "user", "Hello")

    assert messages[-1]["content"] == "Hello"


def test_add_assistant_message():
    messages = create_initial_messages()

    add_chat_message(messages, "assistant", "Hi there!")

    assert messages[-1]["role"] == "assistant"


def test_invalid_role():
    messages = create_initial_messages()

    with pytest.raises(ValueError):
        add_chat_message(messages, "admin", "Hello")


def test_empty_message():
    messages = create_initial_messages()

    with pytest.raises(ValueError):
        add_chat_message(messages, "user", "   ")


def test_system_message_is_hidden():
    messages = create_initial_messages()

    add_chat_message(messages, "user", "Hello")

    visible = get_visible_messages(messages)

    assert len(visible) == 1
    assert visible[0]["role"] == "user"


def test_chat_history_format():
    messages = create_initial_messages()

    add_chat_message(messages, "user", "Hello")
    add_chat_message(messages, "assistant", "Hi!")

    history = format_chat_history(messages)

    assert "**User:**" in history
    assert "**Assistant:**" in history