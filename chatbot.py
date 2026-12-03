"""A small rule-based command-line chatbot using regular expressions."""

from __future__ import annotations

import re
from datetime import datetime
from typing import Callable


def normalize(text: str) -> str:
    """Lowercase and collapse whitespace without removing punctuation."""
    return re.sub(r"\s+", " ", text.strip().lower())


def respond(message: str) -> str:
    """Return a deterministic response for a supported intent."""
    text = normalize(message)
    if not text:
        return "Please type a message so I can respond."

    rules: tuple[tuple[re.Pattern[str], Callable[[], str]], ...] = (
        (re.compile(r"\b(how are you|how're you|how r you|how r u)\b"), lambda: "I'm doing well, thank you! How can I help you?"),
        (re.compile(r"\b(h+i+|hello|hey)\b"), lambda: "Hello! How can I help you?"),
        (re.compile(r"\b(your name|who are you)\b"), lambda: "I'm a simple rule-based chatbot."),
        (re.compile(r"\b(help|what can you do)\b"), lambda: "I can greet you, tell the time, and say goodbye."),
        (re.compile(r"\b(time|what time)\b"), lambda: f"The current time is {datetime.now():%H:%M}."),
        (re.compile(r"\b(bye|goodbye|see you)\b"), lambda: "Goodbye! Have a great day."),
    )
    for pattern, make_response in rules:
        if pattern.search(text):
            return make_response()
    return "I didn't understand that. Try 'help' to see what I can do."


def main() -> None:
    print("Rule-Based Chatbot (type 'quit' to exit)")
    while True:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            return
        if normalize(message) in {"quit", "exit"}:
            print("Bot: Goodbye!")
            return
        print(f"Bot: {respond(message)}")


if __name__ == "__main__":
    main()
