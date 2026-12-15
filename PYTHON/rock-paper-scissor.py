"""A Rock-Paper-Scissors game implemented in Python.

Run this script to play against the computer.
"""
import random

CHOICES = ("Rock", "Paper", "Scissors")
OUTCOME_TIE = "tie"
OUTCOME_USER = "user"
OUTCOME_COMPUTER = "computer"


def print_rules():
    """Print the rules of the game to the console."""
    print("Welcome to Rock-Paper-Scissors!\n")
    print("Winning Rules:")
    print("Rock vs Paper -> Paper wins")
    print("Rock vs Scissors -> Rock wins")
    print("Paper vs Scissors -> Scissors wins\n")


def determine_winner(user_choice_idx, comp_choice_idx):
    """Determine the winner based on choices.

    Returns the outcome constant (tie, user, or computer).
    """
    if user_choice_idx == comp_choice_idx:
        return OUTCOME_TIE
    elif (
        (user_choice_idx == 1 and comp_choice_idx == 3) or
        (user_choice_idx == 2 and comp_choice_idx == 1) or
        (user_choice_idx == 3 and comp_choice_idx == 2)
    ):
        return OUTCOME_USER
    else:
        return OUTCOME_COMPUTER


def get_computer_choice():
    """Return a random choice for the computer (1-3)."""
    return random.choice(range(1, 4))


def get_choice_name(index):
    """Convert choice index to name."""
    return CHOICES[index - 1]


def update_score(scores, outcome):
    """Update score dictionary based on round outcome."""
    if outcome in scores:
        scores[outcome] += 1
    return scores


def format_score(scores):
    """Format scores dictionary into readable summary string."""
    user = scores.get(OUTCOME_USER, 0)
    computer = scores.get(OUTCOME_COMPUTER, 0)
    ties = scores.get(OUTCOME_TIE, 0)
    return f"Score -> User: {user} | Computer: {computer} | Ties: {ties}"


def get_user_choice():
    """Prompt user to select an option (1-3) and return valid choice index."""
    print("Choose an option:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")

    while True:
        try:
            choice = int(input("Enter your choice (1-3): "))
            if 1 <= choice <= 3:
                return choice
            print("Invalid choice, try again.")
        except ValueError:
            print("Invalid input, enter a number.")
        except EOFError:
            print("\nExiting game.")
            return None


def ask_replay():
    """Prompt user whether to play another round. Returns True for yes, False for no."""
    while True:
        try:
            ans = input("\nDo you want to play again? (Y/N): ").strip().lower()
            if ans in ['y', 'n']:
                return ans == 'y'
            print("Please enter Y or N.")
        except EOFError:
            return False


def play_round():
    """Execute a single round of Rock-Paper-Scissors.

    Returns the outcome string, or None if user exited.
    """
    choice = get_user_choice()
    if choice is None:
        return None

    user_choice = get_choice_name(choice)

    print("\nUser choice is:", user_choice)
    print("Now it's Computer's Turn...")

    comp_choice = get_computer_choice()
    computer_choice = get_choice_name(comp_choice)

    print("Computer choice is:", computer_choice)
    print(f"{user_choice} vs {computer_choice}")

    outcome = determine_winner(choice, comp_choice)
    if outcome == OUTCOME_TIE:
        print("<== It's a Tie! ==>")
    elif outcome == OUTCOME_USER:
        print("<== User Wins! ==>")
    else:
        print("<== Computer Wins! ==>")

    return outcome


def main():
    """Main entry point for playing Rock-Paper-Scissors."""
    print_rules()
    scores = {OUTCOME_USER: 0, OUTCOME_COMPUTER: 0, OUTCOME_TIE: 0}

    while True:
        outcome = play_round()
        if outcome is None:
            break

        update_score(scores, outcome)
        print(format_score(scores))

        if not ask_replay():
            break
        print()

    print("\n" + format_score(scores))
    print("Thanks for playing!")


if __name__ == "__main__":
    main()