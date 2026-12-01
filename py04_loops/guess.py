# Name: Russell Hinderman
# Date: December 1, 2026
# Program: guess.py
# Description: A number guessing game. The computer picks a secret number from 1 to 100 and the player guesses it.

import random

# Processing: pick the secret number
secret = random.randint(1, 100)
guesses = 0
guess = 0

print("I'm thinking of a number from 1 to 100.")

# Input and Processing: keep asking until the player gets it
while guess != secret:
    guess = int(input("Your guess: "))
    guesses = guesses + 1
    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")

# Output
print()
print(f"You got it in {guesses} guesses")
print("Guess chart:")
for i in range(1, guesses + 1):
    print("*", end="")
print()
