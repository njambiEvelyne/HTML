import random


WORD_BANK = ("giraffe", "elephant", "penguin", "dolphin", "kangaroo")
MAX_GUESSES = 3


def normalize_guess(guess):
    return guess.strip().casefold()


def play_game(secret_word=None, max_guesses=MAX_GUESSES):
    if secret_word is None:
        secret_word = random.choice(WORD_BANK)

    guess = ""
    guess_count = 0

    while normalize_guess(guess) != secret_word and guess_count < max_guesses:
        remaining = max_guesses - guess_count
        guess = input("Enter guess ({} remaining): ".format(remaining))
        if not guess.strip():
            print("Please enter a word.")
            continue

        if normalize_guess(guess) == "q":
            print("Goodbye!")
            return False

        guess_count += 1

    if normalize_guess(guess) == secret_word:
        print("You win!")
        return True

    print("Out of guesses, you lose!")
    return False


if __name__ == "__main__":
    play_game()
