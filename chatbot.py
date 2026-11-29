"""
Rule-Based Chatbot
==================
A simple command-line chatbot that replies to predefined user inputs using
if-elif-else decision logic inside a continuous loop.

Features:
    - Handles greetings and exit commands
    - Uses if-elif-else logic to choose a response
    - Runs in a continuous loop until the user exits
    - Remembers the user's name during the conversation

Usage:
    python chatbot.py

Requires Python 3.6 or newer. No external libraries are needed.
"""

import random
import re
from datetime import datetime

BOT_NAME = "Aria"

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the developer go broke? Because he used up all his cache.",
    "There are 10 kinds of people: those who understand binary and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
]

GREETING_REPLIES = [
    "Hello! How can I help you today?",
    "Hi there! Nice to meet you.",
    "Hey! What can I do for you?",
]

HELP_TEXT = (
    "Here is what I can do:\n"
    "  - Greet you (try: hello, hi, good morning)\n"
    "  - Chat (try: how are you, what is your name)\n"
    "  - Remember your name (try: my name is Sam)\n"
    "  - Tell the time or date (try: what time is it, what is the date)\n"
    "  - Tell a joke (try: tell me a joke)\n"
    "  - Explain AI (try: what is AI, what is a chatbot)\n"
    "  - Exit (type: bye, exit or quit)"
)


def clean_text(text):
    """Lowercase the text, remove punctuation and pad it with spaces.

    Padding lets us match whole words or phrases safely, so the word 'hi'
    will not accidentally match inside words such as 'this' or 'which'.
    """
    text = text.replace("\u2019", "'").lower()
    words = re.findall(r"[a-z0-9']+", text)
    return " " + " ".join(words) + " "


def contains(cleaned, *phrases):
    """Return True if any of the given words/phrases appears in the text."""
    return any(" " + phrase + " " in cleaned for phrase in phrases)


def get_response(user_input, state):
    """Decide how to reply using if-elif-else rules.

    Returns a tuple: (reply_text, should_exit).
    """
    cleaned = clean_text(user_input)
    name_match = re.search(
        r"\b(?:my name is|call me)\s+([a-z]+)", user_input.lower()
    )
    user_name = state.get("name")

    # 1. Empty input
    if not cleaned.strip():
        return "I didn't catch that. Please type something!", False

    # 2. Exit commands
    elif contains(cleaned, "bye", "goodbye", "exit", "quit",
                  "see you", "see ya", "good night"):
        if user_name:
            return "Goodbye, {}! Have a great day!".format(user_name), True
        return "Goodbye! Have a great day!", True

    # 3. User tells us their name
    elif name_match:
        state["name"] = name_match.group(1).capitalize()
        return "Nice to meet you, {}!".format(state["name"]), False

    # 4. User asks for their own name
    elif contains(cleaned, "what is my name", "what's my name",
                  "whats my name", "do you know my name"):
        if user_name:
            return "Your name is {}.".format(user_name), False
        return "I don't know your name yet. Type 'my name is <name>' to tell me.", False

    # 5. How are you
    elif contains(cleaned, "how are you", "how r u", "how is it going",
                  "how's it going", "what's up", "whats up"):
        return "I'm doing great, thank you for asking! How about you?", False

    # 6. Greetings
    elif contains(cleaned, "hello", "hi", "hey", "howdy", "greetings",
                  "good morning", "good afternoon", "good evening"):
        if user_name:
            return "Hello again, {}! How can I help?".format(user_name), False
        return random.choice(GREETING_REPLIES), False

    # 7. Bot's identity
    elif contains(cleaned, "your name", "who are you", "what are you"):
        return "I'm {}, a simple rule-based chatbot written in Python.".format(BOT_NAME), False

    # 8. Help
    elif contains(cleaned, "help", "what can you do", "commands", "menu"):
        return HELP_TEXT, False

    # 9. Time
    elif contains(cleaned, "time", "what time"):
        return "The current time is {}.".format(datetime.now().strftime("%I:%M %p")), False

    # 10. Date
    elif contains(cleaned, "date", "today", "what day"):
        return "Today is {}.".format(datetime.now().strftime("%A, %d %B %Y")), False

    # 11. Jokes
    elif contains(cleaned, "joke", "funny", "make me laugh"):
        return random.choice(JOKES), False

    # 12. Basic AI concepts
    elif contains(cleaned, "what is ai", "what's ai", "what is artificial intelligence",
                  "what is a chatbot", "how do you work"):
        return (
            "A chatbot is a program that talks with people. I am a rule-based "
            "chatbot: I look for keywords in your message and pick a reply from "
            "a set of predefined rules (if-else logic). I don't learn on my own, "
            "unlike machine learning models."
        ), False

    # 13. Thanks
    elif contains(cleaned, "thanks", "thank", "thx"):
        return "You're welcome! Happy to help.", False

    # 14. Fallback for anything we don't recognise
    else:
        return "Sorry, I don't understand that yet. Type 'help' to see what I can do.", False


def main():
    """Run the chatbot in a continuous loop until the user exits."""
    state = {"name": None}

    print("=" * 50)
    print("  {} - Rule-Based Chatbot".format(BOT_NAME))
    print("  Type 'help' for options or 'bye' to exit.")
    print("=" * 50)
    print("{}: Hello! I'm {}. How can I help you today?".format(BOT_NAME, BOT_NAME))

    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            # Handles Ctrl+C / Ctrl+D so the program never crashes
            print("\n{}: Goodbye! Have a great day!".format(BOT_NAME))
            break

        reply, should_exit = get_response(user_input, state)
        print("{}: {}".format(BOT_NAME, reply))

        if should_exit:
            break


if __name__ == "__main__":
    main()
