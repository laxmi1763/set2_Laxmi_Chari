###Cows and BULL Game

import random
from collections import Counter

def generate_secret():
    # produce a 4-digit string, digits may repeat, leading zeros allowed
    return ''.join(random.choices('0123456789', k=4))

def count_cows_and_bulls(secret: str, guess: str):
    # cows: same digit in same position
    cows = sum(s == g for s, g in zip(secret, guess))

    # For bulls, count total matched digits (regardless of position) then subtract cows.
    # This handles repeated digits correctly.
    secret_counts = Counter(secret)
    guess_counts = Counter(guess)
    total_matches = sum(min(secret_counts[d], guess_counts[d]) for d in secret_counts)
    bulls = total_matches - cows

    return cows, bulls

def valid_guess(input_str: str):
    # valid if exactly 4 characters and all digits
    return len(input_str) == 4 and input_str.isdigit()

def play():
    secret = generate_secret()
    guesses = 0

    print("Welcome to Cows and Bulls!")
    print("I have a 4-digit secret number (digits may repeat).")
    print("Guess until you get 4 cows (all digits correct and in the right position).")
    print("Type 'quit' or 'exit' to stop early.\n")

    while True:
        user_input = input("Enter your 4-digit guess: ").strip()

        if user_input.lower() in ('quit', 'exit'):
            print("You chose to quit. The secret was:", secret)
            break

        if not valid_guess(user_input):
            print("Invalid input. Please enter exactly 4 numeric digits (e.g. 0123).")
            continue

        guesses += 1
        cows, bulls = count_cows_and_bulls(secret, user_input)
        print(f"Cows: {cows}, Bulls: {bulls}")

        if cows == 4:
            print(f"Congratulations! You guessed the secret '{secret}' in {guesses} guess{'es' if guesses != 1 else ''}.")
            break

if __name__ == "__main__":
    play()
