SECRET_WORD = "giraffe"
MAX_GUESSES = 3

guess = ""
guess_count = 0

while guess.lower() != SECRET_WORD and guess_count < MAX_GUESSES:
    guess = input("Enter guess: ")
    guess_count += 1

if guess.lower() == SECRET_WORD:
    print("You win!")
else:
    print("Out of guesses, you lose!")
