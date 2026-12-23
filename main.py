def get_bot_response(message):
    message = message.lower().strip()
    message = message.replace("?", "").replace("!", "").replace(".", "")

    if message == "hello":
        return "Hi! How are you?"

    elif message in ["how are you", "how are u"]:
        return "I am doing great!"

    elif message in ["iam good", "i am good", "i'm good"]:
        return "That's great! What are you learning today?"

    elif message == "bye":
        return "Goodbye! See you again!"

    else:
        return "Sorry, I don't understand."


print("Welcome to My Chatbot!")

while True:
    user_message = input("You: ")

    bot_response = get_bot_response(user_message)

    print(f"Bot: {bot_response}")

    if bot_response == "Goodbye! See you again!":
        break