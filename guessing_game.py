"""A tiny number guessing game — great for your first Python repository!"""

import random


def get_guess():
    """Ask the player for a whole number until they type a valid one."""
    while True:
        text = input("Your guess: ")
        if text.isdigit():
            return int(text)
        print("Please type a whole number (like 7).")


def play_round():
    """Play one round and return True if the player won."""
    secret = random.randint(1, 20)
    attempts = 0
    print("\nI picked a number from 1 to 20.")
    while attempts < 6:
        guess = get_guess()
        attempts += 1

        if guess == secret:
            print(f"You got it in {attempts} tries!")
            return True
        elif guess < secret:
            print("Too low! Try a bigger number.")
        else:
            print("Too high! Try a smaller number.")

    print(f"Out of tries — the number was {secret}.")
    return False


def main():
    wins = 0
    print("=== Number Guessing Game ===")
    while True:
        if play_round():
            wins += 1
        print(f"Wins so far: {wins}")
        again = input("Play again? (y/n): ").lower()
        if again != "y":
            break
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
