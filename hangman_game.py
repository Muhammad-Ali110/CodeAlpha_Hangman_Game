import random
import sys

# Simplified Scope Requirement: Use a small list of 5 predefined words. 
WORD_LIST = ["PYTHON", "CODING", "ALPHA", "INTERN", "GITHUB"]
MAX_INCORRECT_GUESSES = 6 # Simplified Scope Requirement: Limit incorrect guesses to 6. 

# ASCII art for the Hangman stages (reversed for easier indexing: 0 = full, 6 = empty)
# The stage number corresponds to the number of INCORRECT guesses remaining.
# We are displaying the state for incorrect guesses, so 0 incorrect guesses = STAGES[6]
STAGES = [
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    ========
    """, # 6 incorrect guesses
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    ========
    """, # 5 incorrect guesses
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    ========
    """, # 4 incorrect guesses
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    ========
    """, # 3 incorrect guesses
    """
      +---+
      |   |
      O   |
          |
          |
          |
    ========
    """, # 2 incorrect guesses
    """
      +---+
      |   |
          |
          |
          |
          |
    ========
    """, # 1 incorrect guess
    """
      +---+
      |   |
          |
          |
          |
          |
    ========
    """ # 0 incorrect guesses
]

def choose_word(words):
    """Selects a random word from the provided list."""
    return random.choice(words)

def display_game_state(incorrect_guesses_set, correct_guesses_set, word):
    """
    Displays the current hangman stage, the hidden word, and letters already guessed.
    """
    incorrect_guesses = len(incorrect_guesses_set)
    # STAGES is indexed by the number of incorrect guesses.
    remaining_guesses = MAX_INCORRECT_GUESSES - incorrect_guesses
    # Since STAGES[0] is the final, fully drawn stage (6 incorrect), and STAGES[6] is the starting (0 incorrect)
    # The index to use is calculated by subtracting incorrect guesses from max.
    print(STAGES[MAX_INCORRECT_GUESSES - incorrect_guesses])

    # Display the current state of the word
    display_word = ""
    for letter in word:
        if letter in correct_guesses_set:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord: " + display_word)
    print(f"Incorrect Guesses Remaining: {remaining_guesses}")
    print(f"Guessed Letters: {', '.join(sorted(correct_guesses_set | incorrect_guesses_set))}")
    print("-" * 30)

def get_guess(already_guessed):
    """
    Takes and validates a single letter guess from the user.
    """
    while True:
        guess = input("Guess a letter: ").upper()
        
        if len(guess) != 1:
            print("Please enter a single letter.")
        elif not 'A' <= guess <= 'Z':
            print("Please enter a letter of the alphabet.")
        elif guess in already_guessed:
            print("You have already guessed that letter. Try again.")
        else:
            return guess

def hangman():
    """Main function to run the Hangman game."""
    print("WELCOME TO HANGMAN!")
    print("-" * 30)

    # Convert the word to uppercase for case-insensitive matching
    secret_word = choose_word(WORD_LIST).upper()
    
    # Use sets for fast lookup of guessed letters
    incorrect_guesses_set = set()
    correct_guesses_set = set()
    
    # Combined set of all guesses made
    all_guesses = set() 
    
    while True:
        # Display the current state of the game
        display_game_state(incorrect_guesses_set, correct_guesses_set, secret_word)
        
        # Win condition check (before taking a new guess)
        # Check if all letters in the secret word are in the correct_guesses_set
        # Using set comprehension for efficiency
        if all(letter in correct_guesses_set for letter in secret_word):
            print(f"\n🥳 CONGRATULATIONS! You guessed the word: {secret_word}")
            break

        # Loss condition check
        if len(incorrect_guesses_set) >= MAX_INCORRECT_GUESSES:
            print(STAGES[0]) # Display the final, full hangman stage
            print("\nGAME OVER! You ran out of guesses.")
            print(f"The word was: {secret_word}")
            break

        # Get the next guess from the user
        guess = get_guess(all_guesses)
        all_guesses.add(guess)

        # Check if the guess is in the secret word
        if guess in secret_word:
            print("✅ Good guess!")
            correct_guesses_set.add(guess)
        else:
            print("❌ Incorrect guess.")
            incorrect_guesses_set.add(guess)

if __name__ == "__main__":
    hangman()