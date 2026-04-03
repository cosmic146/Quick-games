import random

def get_random_word():
    words = ["python", "programming", "computer", "algorithm", "function", "variable", "loop", "condition", "string", "integer"]
    return random.choice(words).upper()

def display_hangman(attempts):
    stages = [
        """
           -----
           |   |
           |   O
           |  /|\\
           |  / \\
           |
        """,
        """
           -----
           |   |
           |   O
           |  /|\\
           |  /
           |
        """,
        """
           -----
           |   |
           |   O
           |  /|
           |
           |
        """,
        """
           -----
           |   |
           |   O
           |   |
           |
           |
        """,
        """
           -----
           |   |
           |   O
           |
           |
           |
        """,
        """
           -----
           |   |
           |
           |
           |
           |
        """
    ]
    # Convert attempts (6-0) to stage index (5-0)
    stage_index = 6 - attempts - 1
    if stage_index < 0:
        stage_index = 0
    return stages[stage_index]

def play_hangman():
    word = get_random_word()
    word_letters = set(word)
    guessed_letters = set()
    correct_letters = set()
    attempts = 6
    
    print("Welcome to Hangman!")
    print(display_hangman(attempts))
    
    while attempts > 0 and len(word_letters) > 0:
        print(f"\nWord: {' '.join([letter if letter in correct_letters else '_' for letter in word])}")
        print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")
        print(f"Attempts left: {attempts}")
        
        guess = input("Guess a letter: ").upper()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
            
        guessed_letters.add(guess)
        
        if guess in word_letters:
            correct_letters.add(guess)
            word_letters.remove(guess)
            print("Good guess!")
        else:
            attempts -= 1
            print("Wrong guess!")
            print(display_hangman(attempts))
    
    if len(word_letters) == 0:
        print(f"\nCongratulations! You guessed the word: {word}")
    else:
        print(display_hangman(0))
        print(f"\nGame over! The word was: {word}")

if __name__ == "__main__":
    while True:
        play_hangman()
        play_again = input("\nDo you want to play again? (y/n): ").lower()
        if play_again != 'y':
            break
    print("Thanks for playing Hangman!")