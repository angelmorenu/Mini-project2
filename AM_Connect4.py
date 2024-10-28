class Board:
    def __init__(self):
        """Initialize and reset the game board."""
        self.board = [[' ' for _ in range(7)] for _ in range(6)]

    def printBoard(self):
        """Prints the current state of the board with separators."""
        for row in range(6):
            print(f"| {6 - row} | " + " | ".join(self.board[row]) + " |")
            print("---------------------------------")
        print("|R/C| a | b | c | d | e | f | g |")
        print("---------------------------------")

    def validateEntry(self, col):
        """Validate if the column is valid and not full."""
        return 0 <= col < 7 and self.board[0][col] == ' '

    def checkFull(self):
        """Check if the board is full."""
        return all(self.board[0][col] != ' ' for col in range(7))

    def availablePositions(self):
        """Return a list of available positions (formatted as strings)."""
        positions = []
        for col in range(7):
            for row in range(5, -1, -1):
                if self.board[row][col] == ' ':
                    positions.append(f"{chr(col + 97)}{6 - row}")  # e.g., 'a1', 'b1', ...
                    break
        return positions

    def placePiece(self, col, turn):
        """Place the current player's piece in the lowest available position in the column."""
        for r in range(5, -1, -1):
            if self.board[r][col] == ' ':
                self.board[r][col] = turn
                break


class Game:
    def __init__(self):
        """Initialize the game with an empty board and set the first player to 'X'."""
        self.board = Board()
        self.turn = 'X'

    def switchPlayer(self):
        """Switch the player between 'X' and 'O'."""
        self.turn = 'O' if self.turn == 'X' else 'X'

    def validateEntry(self, col):
        """Validate the user's column input."""
        return self.board.validateEntry(col)

    def checkFull(self):
        """Check if the board is full."""
        return self.board.checkFull()

    def checkWin(self):
        """Check if the current player has won."""
        board = self.board.board
        turn = self.turn

        # Check horizontal, vertical, and diagonal lines for a win
        for row in range(6):
            for col in range(7):
                if (col + 3 < 7 and all(board[row][col + i] == turn for i in range(4))) or \
                   (row + 3 < 6 and all(board[row + i][col] == turn for i in range(4))) or \
                   (row + 3 < 6 and col + 3 < 7 and all(board[row + i][col + i] == turn for i in range(4))) or \
                   (row - 3 >= 0 and col + 3 < 7 and all(board[row - i][col + i] == turn for i in range(4))):
                    return True
        return False

    def checkEnd(self):
        """Check if the game is over (win or draw)."""
        if self.checkWin():
            return True
        if self.checkFull():
            print("DRAW! NOBODY WINS!")
            return True
        return False

    def playGame(self):
        """Play a Connect Four game by calling other methods."""
        print("New game: X goes first.\n")
        
        while True:
            self.board.printBoard()
            
            print(f"{self.turn}'s turn.")
            available_positions = self.board.availablePositions()
            if not available_positions:
                print("The board is full! It's a draw!")
                break

            print(f"Available positions are: {available_positions}\n")

            while True:
                move = input("Please enter column-letter and row-number (e.g., a1): ").lower()
                if len(move) == 2 and move[0] in 'abcdefg' and move[1] in '123456':
                    col = ord(move[0]) - 97  # Convert 'a' to 0, 'b' to 1, ..., 'g' to 6
                    if self.validateEntry(col):
                        self.board.placePiece(col, self.turn)
                        break
                    else:
                        print("Invalid move. Try again.")
                else:
                    print("Invalid input format. Please enter a valid position (e.g., a1).")

            if self.checkEnd():
                if self.checkWin():
                    self.board.printBoard()
                    print(f"{self.turn} IS THE WINNER!!!")
                break

            self.switchPlayer()
        
        if input("\nAnother game (y/n)? ").strip().lower() == 'y':
            self.__init__()  # Reset the game
            self.playGame()
        else:
            print("Thank you for playing!")


if __name__ == "__main__":
    game = Game()
    game.playGame()
