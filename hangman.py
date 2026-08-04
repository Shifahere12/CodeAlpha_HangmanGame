"""
CodeAlpha Python Programming Internship
Task 1: Hangman Game

Goal:
- Text-based Hangman game.
- Player guesses a word one letter at a time.
- 5 predefined words, no file/API needed.
- Limit incorrect guesses to 6.
"""

import random


WORDS = ["python", "hangman", "internship", "keyboard", "developer"]

MAX_WRONG_GUESSES = 6

# Simple ASCII art for each stage of wrong guesses (0 to 6 wrong guesses)
HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def choose_word():
    """Pick a random word from the list."""
    return random.choice(WORDS)


def display_progress(word, guessed_letters):
    """
    Shows the word with unguessed letters as underscores.
    e.g. word = "python", guessed = {'p', 'o'} -> 'p _ t _ o n'
    """
    display = [letter if letter in guessed_letters else "_" for letter in word]
    return " ".join(display)


def get_guess(guessed_letters):
    """
    Asks the player for a single letter.
    Keeps asking until they give a valid, new, single letter.
    """
    while True:
        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        return guess


def play_game():
    word = choose_word()
    guessed_letters = set()
    wrong_guesses = 0

    print("=== Hangman ===")
    print(f"The word has {len(word)} letters. You have {MAX_WRONG_GUESSES} wrong guesses allowed.\n")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print(HANGMAN_STAGES[wrong_guesses])
        print("Word:", display_progress(word, guessed_letters))
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")
        if guessed_letters:
            print("Guessed so far:", ", ".join(sorted(guessed_letters)))
        print()

        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

        # Check for win: every letter of the word has been guessed
        if all(letter in guessed_letters for letter in word):
            print(HANGMAN_STAGES[wrong_guesses])
            print(f"You won! The word was '{word}'.")
            return

    # If the loop ends without returning, the player ran out of guesses
    print(HANGMAN_STAGES[wrong_guesses])
    print(f"Game over! You ran out of guesses. The word was '{word}'.")


def main():
    while True:
        play_game()

        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
