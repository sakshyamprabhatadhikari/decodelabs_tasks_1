# Rule-Based Chatbot

A simple command-line chatbot written in Python that responds to predefined user inputs using **if-elif-else** logic inside a **continuous loop**.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Sample Conversation](#sample-conversation)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Customizing the Chatbot](#customizing-the-chatbot)
- [Key Skills Demonstrated](#key-skills-demonstrated)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [License](#license)

## Overview

This project is a beginner-friendly introduction to chatbots and basic AI concepts. The chatbot (named **Aria**) does not use machine learning. Instead, it follows a fixed set of rules: it scans the user's message for known keywords and picks the matching reply using `if-elif-else` statements.

## Features

- **Greetings**: responds to hello, hi, hey, good morning, and more
- **Exit commands**: ends the conversation on bye, goodbye, exit, quit, and more
- **If-else decision logic**: every reply is chosen by a clear chain of rules
- **Continuous loop**: keeps running until the user chooses to exit
- **Name memory**: remembers your name during the conversation
- **Time and date**: tells the current time and date
- **Jokes**: tells a random programming joke
- **Basic AI explanation**: explains what a chatbot and AI are
- **Safe input matching**: matches whole words only, so "hi" does not trigger inside "this"
- **Crash-proof**: handles empty input, `Ctrl+C` and `Ctrl+D` gracefully

## Requirements

- Python 3.6 or newer
- No external libraries (uses only the Python standard library)

Check your Python version:

```bash
python --version
```

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/<your-username>/rule-based-chatbot.git
   ```

2. Move into the project folder:

   ```bash
   cd rule-based-chatbot
   ```

## Usage

Run the chatbot:

```bash
python chatbot.py
```

On some systems you may need to use `python3` instead:

```bash
python3 chatbot.py
```

Type `help` to see everything the chatbot can do. Type `bye`, `exit` or `quit` to leave.

## Sample Conversation

```text
==================================================
  Aria - Rule-Based Chatbot
  Type 'help' for options or 'bye' to exit.
==================================================
Aria: Hello! I'm Aria. How can I help you today?
You: hello
Aria: Hi there! Nice to meet you.
You: my name is Sam
Aria: Nice to meet you, Sam!
You: how are you?
Aria: I'm doing great, thank you for asking! How about you?
You: tell me a joke
Aria: Why do programmers prefer dark mode? Because light attracts bugs!
You: what is a chatbot
Aria: A chatbot is a program that talks with people. I am a rule-based chatbot: I look for keywords in your message and pick a reply from a set of predefined rules (if-else logic). I don't learn on my own, unlike machine learning models.
You: bye
Aria: Goodbye, Sam! Have a great day!
```

## How It Works

1. The program prints a welcome banner and enters a `while True` loop.
2. In each iteration it reads the user's input with `input()`.
3. The input is cleaned: converted to lowercase, with punctuation removed.
4. `get_response()` checks the cleaned text against a chain of `if-elif-else` rules, in priority order.
5. The first matching rule returns a reply and a flag saying whether the chatbot should exit.
6. The reply is printed. If the exit flag is set, the loop ends with `break`.

```text
Start
  |
  v
Read user input  <-------------------+
  |                                  |
  v                                  |
Clean the text                       |
  |                                  |
  v                                  |
Match against rules (if-elif-else)   |
  |                                  |
  v                                  |
Print reply                          |
  |                                  |
  v                                  |
Exit command? --- No ----------------+
  |
 Yes
  |
  v
End
```

### Rule priority

| Order | Rule | Example input |
|-------|------|---------------|
| 1 | Empty input | *(just pressing Enter)* |
| 2 | Exit commands | `bye`, `exit`, `quit` |
| 3 | User shares their name | `my name is Sam` |
| 4 | User asks their name | `what is my name` |
| 5 | How are you | `how are you` |
| 6 | Greetings | `hello`, `hi`, `good morning` |
| 7 | Bot identity | `what is your name` |
| 8 | Help | `help` |
| 9 | Time | `what time is it` |
| 10 | Date | `what is the date` |
| 11 | Jokes | `tell me a joke` |
| 12 | AI concepts | `what is AI` |
| 13 | Thanks | `thank you` |
| 14 | Anything else | Fallback reply |

## Project Structure

```text
rule-based-chatbot/
├── chatbot.py    # Main chatbot program
└── README.md     # Project documentation
```

## Customizing the Chatbot

**Add a new rule**: add a new `elif` branch inside `get_response()` in `chatbot.py`:

```python
elif contains(cleaned, "weather", "temperature"):
    return "I can't check the weather yet, but I hope it's nice!", False
```

**Add more jokes**: append new strings to the `JOKES` list.

**Rename the bot**: change the `BOT_NAME` constant at the top of the file.

## Key Skills Demonstrated

- **Control flow**: `while` loop, `break`, and `try/except`
- **Decision-making logic**: `if-elif-else` rule chains with priority ordering
- **String processing**: normalizing text with regular expressions
- **Functions**: separating logic into small, reusable functions
- **Basic AI concepts**: rule-based systems, pattern matching, and the difference between rule-based chatbots and machine learning

## Limitations

- The chatbot only understands the keywords and phrases written in its rules.
- It has no real understanding of language or context.
- Memory is limited to the current session (your name is forgotten when the program closes).

## Future Improvements

- Add more topics and rules
- Store conversation history in a file
- Use a dictionary of patterns and responses instead of a long `if-elif` chain
- Add fuzzy matching to tolerate spelling mistakes
- Build a graphical or web interface
- Upgrade to an NLP or machine-learning approach

## License

This project is licensed under the MIT License. Feel free to use and modify it.

## Author

**Sakshyam Prabhat Adhikari**
GitHub: [@sakshyamprabhatadhikari](https://github.com/sakshyamprabhatadhikari)
