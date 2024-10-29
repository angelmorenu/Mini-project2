def print_board(board):
    print("_________________")
    print("|R\\C| 0 | 1 | 2 |")
    print("_________________")
    for row in range(3):
        print(f"| {row} | " + " | ".join(board[row]) + " |")
        print("_________________")
        print()

def reset_board():
    return [[" " for _ in range(3)] for _ in range(3)]

def validate_entry(row, col, board):
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " "

def check_full(board):
    return all(cell != " " for row in board for cell in row)

def check_win(board, turn):
    for i in range(3):
        if all(cell == turn for cell in board[i]):  # Check row
            return True
        if all(board[j][i] == turn for j in range(3)):  # Check column
            return True
    if all(board[i][i] == turn for i in range(3)):  # Check diagonal
        return True
    if all(board[i][2 - i] == turn for i in range(3)):  # Check other diagonal
        return True
    return False

def check_end(board, turn):
    return check_win(board, turn) or check_full(board)

def main():
    while True:
        board = reset_board()
        turn = 'X'
        print("New Game: X goes first.\n")
        
        while True:
            print_board(board)
            
            while True:
              print(f"{turn}'s turn.")
              try:
                    move = input(f"Where do you want your {turn} placed?\nPlease enter row number and column number separated by a comma.\n")
                    row, col = map(int, move.split(','))

                    # Check if the entry is valid
                    if not (0 <= row < 3 and 0 <= col < 3):
                        print(f"You have entered row #{row}\n\t  and column #{col}")
                        print("Invalid entry: try again.")
                        print("Row & column numbers must be either 0, 1, or 2.\n")
                        continue
                    
                    # Check if the cell is already taken
                    if not validate_entry(row, col, board):
                        print(f"You have entered row #{row}\n\t  and column #{col}")  # Confirmation message
                        print("That cell is already taken.")
                        print("Please make another selection.\n")
                        continue
                    
                    # If valid, place the mark
                    board[row][col] = turn
                    print(f"You have entered row #{row}\n\t  and column #{col}")  # Confirmation message
                    print("Thank you for your selection.")  # Additional confirmation message
                    break  # Valid move, exit the loop

              except ValueError:
                        print(f"You have entered row #{row}\n\t  and column #{col}")
                        print("Invalid entry: try again.")
                        print("Row & column numbers must be either 0, 1, or 2.\n")
                        continue

            if check_end(board, turn):
                if check_win(board, turn):
                    print(f"{turn} IS THE WINNER!!!")
                else:
                    print("DRAW! NOBODY WINS!")
                print_board(board)
                if input("Another game? Enter Y or y for yes.\n").lower() != 'y':
                    print("Thank you for playing!")
                    return  # Exit the program
                else:
                    break  # Restart the game loop

            # Switch turns
            turn = 'O' if turn == 'X' else 'X'

if __name__ == "__main__":
    main()