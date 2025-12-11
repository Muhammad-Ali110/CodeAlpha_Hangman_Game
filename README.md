# CodeAlpha_Hangman_Game

## 🕹️ Hangman Game - Python Internship Task 1

This repository contains the solution for **Task 1: Hangman Game**, as part of the CodeAlpha Python Programming Internship.

The goal is to create a simple, text-based version of the classic Hangman game, following the simplified scope requirements.

### Key Features

* [cite_start]**Predefined Word List:** Uses a small, hardcoded list of 5 words (`PYTHON`, `CODING`, `ALPHA`, `INTERN`, `GITHUB`).
* [cite_start]**Guess Limit:** The player is allowed a maximum of **6 incorrect guesses**.
* [cite_start]**Console-Based:** The game runs entirely in the console using basic text input and output, without any external graphics or audio.
* **Visual Feedback:** Uses ASCII art to visually represent the Hangman stage based on the number of incorrect guesses.

### ⚙️ Concepts Used

[cite_start]This project utilizes fundamental Python concepts:
* `random` module for selecting a secret word.
* `while` loop for the main game structure.
* `if-else` statements for processing guesses and checking win/loss conditions.
* Strings for handling the secret word and displaying the hidden word state.
* Lists/Sets for managing the word list and tracking guessed letters.

### 🚀 How to Run the Game

1.  **Prerequisites:** Ensure you have Python installed (version 3.x is recommended).
2.  **Clone the Repository:** (Once uploaded to GitHub)
    ```bash
    git clone [https://github.com/YourUsername/CodeAlpha_Hangman_Game.git](https://github.com/YourUsername/CodeAlpha_Hangman_Game.git)
    cd CodeAlpha_Hangman_Game
    ```
3.  **Run the Script:** Execute the Python file from your terminal:
    ```bash
    python hangman_game.py
    ```

### 🎮 Gameplay

1.  The game will randomly select a word.
2.  The current state of the hangman and the hidden word (e.g., `_ _ _ _ _ _`) will be displayed.
3.  You will be prompted to "Guess a letter:".
4.  Enter a single letter.
5.  The program will validate your input and check if the letter is in the secret word.
6.  Correct guesses reveal the letter in the word. Incorrect guesses add a part to the Hangman figure, and your remaining guesses decrease.
7.  The game ends when you either guess the entire word (Win) or the Hangman figure is complete (Loss).

---

Please let me know if you would like me to proceed with the code and documentation for the next task: **TASK 2: Stock Portfolio Tracker**.