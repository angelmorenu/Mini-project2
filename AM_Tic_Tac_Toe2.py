class Board:
    def __init__(self):
        """Initialize the board with empty spaces."""
        self.c = [[" " for _ in range(3)] for _ in range(3)]

    def printBoard(self):
        """Display the current state of the board."""
        BOARD_HEADER = "-----------------\n|R\\C| 0 | 1 | 2 |\n-----------------"
        print(BOARD_HEADER)
        for i in range(3):
            print(f"| {i} | {' | '.join(self.c[i])} |")
            print("-----------------")

# Define the Game class to implement the game logic
class Game:
    def __init__(self):
        """Initialize the game with a new board and set 'X' as the starting player."""
        self.board = Board()
        self.turn = 'X'

    def switchPlayer(self):
        """Switch the current player from 'X' to 'O' or vice versa."""
        self.turn = 'O' if self.turn == 'X' else 'X'

    def validateEntry(self, row, col):
        """Check if the chosen cell is within bounds and available."""
        return 0 <= row < 3 and 0 <= col < 3 and self.board.c[row][col] == " "

    def checkFull(self):
        """Check if the board is full (no empty spaces)."""
        return all(cell != " " for row in self.board.c for cell in row)

    def checkWin(self):
        """Check if the current player has won the game."""
        c = self.board.c
        # Check rows, columns, and both diagonals for a win
        for i in range(3):
            if all(c[i][j] == self.turn for j in range(3)):  # Check rows
                return True
            if all(c[j][i] == self.turn for j in range(3)):  # Check columns
                return True
        if all(c[i][i] == self.turn for i in range(3)):  # Check main diagonal
            return True
        if all(c[i][2-i] == self.turn for i in range(3)):  # Check anti-diagonal
            return True
        return False

    def checkEnd(self):
        """Check if the game has ended, either by a win or a draw."""
        return self.checkWin() or self.checkFull()

    def playGame(self):
        """Play the Tic-Tac-Toe game by managing turns, validating moves, and checking for end conditions."""
        print("Welcome to Tic-Tac-Toe!")
        while True:
            self.board.printBoard()
            print(f"{self.turn}'s turn.")
            while True:
                try:
                    move = input(f"Enter row and column for {self.turn} (e.g., 0,1): ")
                    row, col = map(int, move.split(','))
                    if self.validateEntry(row, col):
                        self.board.c[row][col] = self.turn
                        break
                    else:
                        print("Invalid move. The cell is either out of range or already taken. Try again.")
                except ValueError:
                    print("Invalid input. Please enter row and column as two numbers separated by a comma.")
            
            if self.checkEnd():
                self.board.printBoard()
                if self.checkWin():
                    print(f"Player {self.turn} wins!")
                else:
                    print("It's a draw!")
                if input("Play again? (Y/y for yes): ").lower() != 'y':
                    print("Thank you for playing!")
                    break
                else:
                    self.__init__()  # Reset the game
            else:
                self.switchPlayer()

# Main function to start the game
def main():
    game = Game()
    game.playGame()

# Run the main function if the script is executed
if __name__ == "__main__":
    main()