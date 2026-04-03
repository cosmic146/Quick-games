import random

def guess_the_number():
    print("Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 100.")
    
    # Generate random number
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Enter your guess (1-100). You have {max_attempts - attempts} attempts left: "))
            
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
                
            attempts += 1
            
            if guess == secret_number:
                print(f"Congratulations! You guessed it in {attempts} attempts!")
                return
            elif guess < secret_number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")
                
        except ValueError:
            print("Please enter a valid number.")
    
    print(f"Sorry, you've used all {max_attempts} attempts. The number was {secret_number}.")

if __name__ == "__main__":
    while True:
        guess_the_number()
        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again != 'y':
            break
    print("Thanks for playing!")