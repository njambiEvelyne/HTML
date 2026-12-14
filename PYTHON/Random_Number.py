SECRET_WORD = "giraffe"
MAX_GUESSES = 3


def normalize_guess(guess):
    return guess.strip().casefold()


def play_game(secret_word=SECRET_WORD, max_guesses=MAX_GUESSES):
    guess = ""
    guess_count = 0

    while normalize_guess(guess) != secret_word and guess_count < max_guesses:
        guess = input("Enter guess: ")
        guess_count += 1

    if normalize_guess(guess) == secret_word:
        print("You win!")
        return True

    print("Out of guesses, you lose!")
    return False


if __name__ == "__main__":
    play_game()
