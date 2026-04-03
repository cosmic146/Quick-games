def print_board(board):
    for i, row in enumerate(board):
        display_row = []
        for j, cell in enumerate(row):
            if cell == " ":
                display_row.append(str(i*3 + j + 1))
            else:
                display_row.append(cell)
        print(" | ".join(display_row))
        if i < 2:
            print("-" * 5)

def check_winner(board, player):
    # Check rows, columns, diagonals
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2-i] == player for i in range(3)):
        return True
    return False

def is_full(board):
    return all(board[i][j] != " " for i in range(3) for j in range(3))

def get_available_moves(board):
    moves = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                moves.append((i, j))
    return moves

def bot_move(board, bot_player):
    opponent = "O" if bot_player == "X" else "X"
    
    # Check if bot can win
    for row, col in get_available_moves(board):
        board[row][col] = bot_player
        if check_winner(board, bot_player):
            board[row][col] = " "  # Reset for actual move
            return row, col
        board[row][col] = " "  # Reset
    
    # Check if opponent can win and block
    for row, col in get_available_moves(board):
        board[row][col] = opponent
        if check_winner(board, opponent):
            board[row][col] = " "  # Reset for actual move
            return row, col
        board[row][col] = " "  # Reset
    
    # Play center if available
    if board[1][1] == " ":
        return 1, 1
    
    # Play corners
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    for row, col in corners:
        if board[row][col] == " ":
            return row, col
    
    # Play any available move
    available = get_available_moves(board)
    return available[0] if available else None

def select_mode():
    while True:
        print("Select game mode:")
        print("1. Player vs Player")
        print("2. Player vs Bot")
        try:
            choice = int(input("Enter 1 or 2: "))
            if choice == 1:
                return "pvp"
            elif choice == 2:
                return "bot"
            else:
                print("Invalid choice! Enter 1 or 2.")
        except ValueError:
            print("Invalid input! Enter 1 or 2.")

def play_game(mode):
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    bot_player = "O" if mode == "bot" else None
    
    while True:
        print_board(board)
        
        if mode == "bot" and current_player == bot_player:
            print(f"Bot ({bot_player}) is thinking...")
            row, col = bot_move(board, bot_player)
            if row is not None and col is not None:
                board[row][col] = bot_player
                position = row * 3 + col + 1
                print(f"Bot placed {bot_player} at position {position}")
        else:
            try:
                position = int(input(f"Player {current_player}, enter position (1-9): "))
                if 1 <= position <= 9:
                    row = (position - 1) // 3
                    col = (position - 1) % 3
                    if board[row][col] == " ":
                        board[row][col] = current_player
                    else:
                        print("Cell already taken!")
                        continue
                else:
                    print("Invalid position! Enter a number 1-9.")
                    continue
            except ValueError:
                print("Invalid input! Enter a number 1-9.")
                continue
        
        if check_winner(board, current_player):
            print_board(board)
            if mode == "bot" and current_player == bot_player:
                print("Bot wins!")
            else:
                print(f"Player {current_player} wins!")
            break
        elif is_full(board):
            print_board(board)
            print("It's a tie!")
            break
        
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    mode = select_mode()
    play_game(mode)