import random

words = ["apple", "banana", "cherry", "orange", "grape"]
secret_word = random.choice(words)
guessed_letters = []
incorrect_attempts = 0
max_attempts = 6

print("--- Welcome to Hangman Game ---")

while incorrect_attempts < max_attempts:
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print(f"Attempts remaining: {max_attempts - incorrect_attempts}")

    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You guessed the word!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try again.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!")
    else:
        print("Wrong guess!")
        incorrect_attempts += 1

if incorrect_attempts == max_attempts:
    print(f"\nGame Over! The correct word was: {secret_word}")