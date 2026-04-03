import random
import time

def create_board(size=4):
    # Create pairs of numbers
    numbers = list(range(1, (size * size) // 2 + 1)) * 2
    random.shuffle(numbers)
    
    # Create the board
    board = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(numbers.pop())
        board.append(row)
    
    return board

def display_board(board, revealed):
    print("\n  ", end="")
    for i in range(len(board)):
        print(f"{i} ", end="")
    print()
    
    for i in range(len(board)):
        print(f"{i} ", end="")
        for j in range(len(board[i])):
            if (i, j) in revealed:
                print(f"{board[i][j]} ", end="")
            else:
                print("* ", end="")
        print()

def play_memory_game():
    size = 4
    board = create_board(size)
    revealed = set()
    matches = 0
    total_pairs = (size * size) // 2
    attempts = 0
    
    print("Welcome to Memory Game!")
    print("Match pairs of numbers by entering row and column coordinates.")
    print("For example: 0 1")
    
    while matches < total_pairs:
        display_board(board, revealed)
        
        try:
            # First card
            print("\nEnter coordinates for first card (row col): ")
            r1, c1 = map(int, input().split())
            
            if (r1, c1) in revealed:
                print("That card is already revealed!")
                continue
                
            if not (0 <= r1 < size and 0 <= c1 < size):
                print("Invalid coordinates!")
                continue
            
            # Second card
            print("Enter coordinates for second card (row col): ")
            r2, c2 = map(int, input().split())
            
            if (r2, c2) in revealed:
                print("That card is already revealed!")
                continue
                
            if not (0 <= r2 < size and 0 <= c2 < size):
                print("Invalid coordinates!")
                continue
                
            if (r1, c1) == (r2, c2):
                print("You can't pick the same card twice!")
                continue
            
            attempts += 1
            
            # Reveal both cards
            revealed.add((r1, c1))
            revealed.add((r2, c2))
            
            display_board(board, revealed)
            
            if board[r1][c1] == board[r2][c2]:
                print("Match found!")
                matches += 1
            else:
                print("No match!")
                time.sleep(2)
                revealed.remove((r1, c1))
                revealed.remove((r2, c2))
                
        except ValueError:
            print("Please enter two numbers separated by space.")
    
    print(f"\nCongratulations! You completed the game in {attempts} attempts!")
    print(f"You found all {total_pairs} pairs.")

if __name__ == "__main__":
    while True:
        play_memory_game()
        play_again = input("\nDo you want to play again? (y/n): ").lower()
        if play_again != 'y':
            break
    print("Thanks for playing Memory Game!")