"""Play a command-line word guessing game.

Run with ``python PYTHON/Random_Number.py``, choose a difficulty, and guess
the randomly selected word. Enter ``q`` during a round to quit.
"""

import random


WORD_BANK = ("giraffe", "elephant", "penguin", "dolphin", "kangaroo")
MAX_GUESSES = 3
DIFFICULTIES = {"easy": 5, "normal": MAX_GUESSES, "hard": 2}


def normalize_guess(guess):
    return guess.strip().casefold()


def choose_difficulty():
    while True:
        choice = input("Choose difficulty (easy, normal, hard): ").strip().casefold()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Please choose easy, normal, or hard.")


def play_game(secret_word=None, max_guesses=MAX_GUESSES):
    if secret_word is None:
        secret_word = random.choice(WORD_BANK)

    guess = ""
    guess_count = 0
    previous_guesses = set()

    while normalize_guess(guess) != secret_word and guess_count < max_guesses:
        remaining = max_guesses - guess_count
        guess = input("Enter guess ({} remaining): ".format(remaining))
        if not guess.strip():
            print("Please enter a word.")
            continue

        if normalize_guess(guess) == "q":
            print("Goodbye!")
            return None

        if normalize_guess(guess) in previous_guesses:
            print("You already guessed that word.")
            continue

        previous_guesses.add(normalize_guess(guess))
        guess_count += 1
        if normalize_guess(guess) != secret_word:
            print("Hint: the word starts with '{}'.".format(secret_word[0]))

    if normalize_guess(guess) == secret_word:
        print("You win!")
        return True

    print("Out of guesses, you lose! The word was '{}'.".format(secret_word))
    return False


def main():
    try:
        max_guesses = choose_difficulty()
        while play_game(max_guesses=max_guesses) is not None:
            answer = input("Play again? (y/n): ").strip().casefold()
            if answer != "y":
                break
    except EOFError:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
