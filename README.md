# Hangman Game 🎮

This is **Task 1** of my **CodeAlpha Python Programming Internship**.

## About the Project
A simple command-line **Hangman** game built in Python. The program randomly selects a word, and the player must guess it letter by letter within a limited number of incorrect attempts.

## Features
- Random word selection from a predefined word list
- Tracks guessed letters and displays the word progress (`_ _ _ _`)
- Limits incorrect guesses to 6 attempts
- Prevents re-guessing the same letter
- Displays win/loss messages along with the correct word

## Tech Stack
- **Language:** Python 3
- **Modules used:** `random` (built-in)

## How to Run
1. Clone this repository
   ```bash
   git clone https://github.com/lupanesanskar/codealpha-hangman-task1
   cd codealpha-hangman-task1
   ```
2. Run the script
   ```bash
   python hangman.py
   ```
3. Guess one letter at a time when prompted, and try to complete the word before running out of attempts!

## Sample Gameplay
```
Welcome to Hangman!

Word: _ _ _ _ _ 
Incorrect guesses left: 6
Guess a letter: a
Wrong guess!

Word: _ _ _ _ _ 
Incorrect guesses left: 5
Guess a letter: o
Correct guess!
```

## Project Structure
```
─ hangman.py     # Main game logic
─ README.md      # Project documentation
```

## Acknowledgment
This project was completed as part of the **CodeAlpha Internship Program** – Python Programming Track (Task 1).

---
