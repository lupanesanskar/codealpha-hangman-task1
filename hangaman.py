# Hangama Game

import random

words = ["python", "apple", "tiger", "computer", "school"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("Welcome to Hangman!")

while incorrect_guesses < max_incorrect_guesses:
    
    # Display the current word
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:",
          max_incorrect_guesses - incorrect_guesses)

    # Check if the word is completely guessed
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word)
        break

    guess = input("Guess a letter: ").lower()

    # Check if the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter.")
    else:
        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            incorrect_guesses += 1

# Game over
if incorrect_guesses == max_incorrect_guesses:
    print("\nGame Over!")
    print("The correct word was:", word)