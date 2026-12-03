SECRET_WORD = "giraffe"
MAX_GUESSES = 3


def normalize_guess(guess):
    return guess.strip().casefold()


guess = ""
guess_count = 0

while normalize_guess(guess) != SECRET_WORD and guess_count < MAX_GUESSES:
    guess = input("Enter guess: ")
    guess_count += 1

if normalize_guess(guess) == SECRET_WORD:
    print("You win!")
else:
    print("Out of guesses, you lose!")
