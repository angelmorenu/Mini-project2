# Description: Tic-Tac-Toe game implementation in Python

class Board:
    def __init__(self):
        # Initialize the board with empty cells
        self.c = [[" " for _ in range(3)] for _ in range(3)]
    
    def printBoard(self):
        # Display the current state of the board
        print("-----------------")
        print("|R\C| 0 | 1 | 2 |")
        print("-----------------")
        for i, row in enumerate(self.c):
            print(f"| {i} | " + " | ".join(row) + " |")
            print("-----------------")

class Game:
    def __init__(self):
        self.board = Board()
        self.turn = 'X'

        # Switch between players X and O    
    def switchPlayer(self):

        self.turn = 'O' if self.turn == 'X' else 'X'

        # Validate if the input is within the board limits and the cell is empty
    def validateEntry(self, row, col):

        return 0 <= row < 3 and 0 <= col < 3 and self.board.c[row][col] == " "
    
        # Check if the board is full (no empty cells)
    def checkFull(self):

        return all(cell != " " for row in self.board.c for cell in row)

        # Check all winning conditions for the current player
    def checkWin(self):
        c = self.board.c
        return any(all(c[i][j] == self.turn for j in range(3)) for i in range(3)) or                any(all(c[i][j] == self.turn for i in range(3)) for j in range(3)) or                all(c[i][i] == self.turn for i in range(3)) or                all(c[i][2 - i] == self.turn for i in range(3))

        # Check if the game has ended either with a win or a draw
    def checkEnd(self):
        return self.checkWin() or self.checkFull()

        # Main game loop to play Tic-Tac-Toe
    def playGame(self):
        while True:
            self.board.printBoard()
            print(f"{self.turn}'s turn.")

            # Input and validation loop
            while True:
                try:
                    move = input("Enter row and column separated by a comma (e.g., 1,2): ")
                    row, col = map(int, move.split(','))
                    if self.validateEntry(row, col):
                        self.board.c[row][col] = self.turn
                        break
                    else:
                        print("Invalid move. Try again.")
                except ValueError:
                    print("Invalid input format. Please enter row and column as numbers separated by a comma.")

            # Check for game end condition
            if self.checkEnd():
                self.board.printBoard()
                if self.checkWin():
                    print(f"{self.turn} IS THE WINNER!")
                else:
                    print("DRAW! NOBODY WINS!")
                break  # End the current game

            # Switch turn for the next player
            self.switchPlayer()

# Main function to initialize and start the game
def main():
    while True:
        game = Game()
        game.playGame()
        if input("Play another game? (Y/y for yes): ").lower() != 'y':
            print("Thank you for playing!")
            break

# Run the game if this script is executed
if __name__ == "__main__":
    main()
