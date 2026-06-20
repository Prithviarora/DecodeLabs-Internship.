import re

# Response dictionary maps keywords and phrases to bot replies.
RESPONSES = {
    ("hello", "hi", "hey", "greetings", "good morning", "good afternoon", "good evening"): "Hello! How can I help you today?",
    ("how are you", "how are you doing", "how's it going", "how are things"): "I'm doing well, thanks for asking!",
    ("what is your name", "who are you", "your name"): "I'm DecodeLabs' rule-based chatbot.",
    ("thank you", "thanks", "thx"): "You're welcome!",
    ("help", "what can you do", "commands", "options"): "You can greet me, ask my name, ask for help, or say bye to exit.",
    ("tell me a joke", "joke", "make me laugh"): "Why did the computer get cold? Because it left its Windows open!",
}

EXIT_COMMANDS = {"bye", "exit", "quit", "goodbye", "see you"}

BANNER = "\n" + "=" * 50 + "\nRULE-BASED AI CHATBOT\n" + "=" * 50


def normalize_text(text: str) -> str:
    """Convert input to lowercase and remove non-alphanumeric characters."""
    text = text.lower().strip()
    return re.sub(r"[^a-z0-9\s]", "", text)


def get_response(user_input: str) -> str:
    """Return the best response for a given user input."""
    if not user_input:
        return "Please say something so I can help."

    normalized = normalize_text(user_input)

    if normalized in EXIT_COMMANDS:
        return "exit"

    for keywords, reply in RESPONSES.items():
        for keyword in keywords:
            if keyword in normalized:
                return reply

    return "Sorry, I don't understand that. Type 'help' to see what I can do."


def main() -> None:
    print(BANNER)
    print("Type 'help' for options or 'bye' to exit.")

    while True:
        user_input = input("\nYou: ")
        reply = get_response(user_input)

        if reply == "exit":
            print("Bot: Goodbye! Have a great day.")
            break

        print(f"Bot: {reply}")

    print("\nChatbot Session Ended.")


if __name__ == "__main__":
    main()