"""A small, interactive console Hangman game."""

import random

WORDS = (
    "PYTHON", "FUNCTION", "VARIABLE", "PROGRAM", "COMPUTER",
    "KEYBOARD", "DEVELOPER", "ALGORITHM", "TERMINAL", "DATABASE",
)
MAX_MISSES = 6
GALLOWS = (
    "  +---+\n  |   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n=========",
)


def play() -> None:
    word = random.choice(WORDS)
    guessed: set[str] = set()
    misses = 0

    print("Welcome to Hangman! Guess the hidden word one letter at a time.")
    while misses < MAX_MISSES:
        print("\n" + GALLOWS[misses])
        print("Word: " + " ".join(letter if letter in guessed else "_" for letter in word))
        print(f"Incorrect guesses ({misses}/{MAX_MISSES}): " + (", ".join(sorted(guessed - set(word))) or "none"))
        raw = input("Guess a letter: ").strip().upper()
        if len(raw) != 1 or not raw.isalpha():
            print("Please enter one letter from A to Z.")
            continue
        if raw in guessed:
            print("You already guessed that letter; no attempt was lost.")
            continue
        guessed.add(raw)
        if raw not in word:
            misses += 1
            print("Sorry, that letter is not in the word.")
        elif all(letter in guessed for letter in word):
            print("\n" + GALLOWS[misses])
            print(f"You win! The word was {word}.")
            return

    print("\n" + GALLOWS[MAX_MISSES])
    print(f"Game over. The word was {word}.")


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended.")
