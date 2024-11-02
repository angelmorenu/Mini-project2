# Description: This Tic Tac Toe game can be played by a human against a model that has been trained to predict optimal moves for the 'O' player.

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import random

class Board:
    def __init__(self):
        # Initialize a 3x3 board with empty cells
        self.c = [[0 for _ in range(3)] for _ in range(3)]

    # # Display the current state of the board 
    def printBoard(self):
        print("-----------------")
        print("|R\C| 0 | 1 | 2 |")
        print("-----------------")
        for i, row in enumerate(self.c):
            row_display = ["X" if cell == 1 else "O" if cell == -1 else " " for cell in row]
            print(f"| {i} | " + " | ".join(row_display) + " |")
            print("-----------------")

    # # Convert the 2D board to a flat list
    def to_flat_list(self):
        return [cell for row in self.c for cell in row]
    
    # # Update the board with the player's move
    def update(self, row, col, player_value):
        self.c[row][col] = player_value


class Game:
    def __init__(self):
        self.board = Board()
        self.turn = 1  # Start with player X (represented by 1)
        self.model = self.train_model()

    # Load dataset and train a model to predict optimal moves for 'O'
    def train_model(self):
        data = np.loadtxt('tictac_single.txt')
        X = data[:, :-1]  # Board states
        y = data[:, -1]   # Optimal moves for player O
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)

            # Evaluate the model and round the accuracy
        accuracy = model.score(X_test, y_test)
        print("Model trained with accuracy:", round(accuracy, 3))  # Rounding to 3 decimal places
        return model


    # Switch between players X (1) and O (-1)
    def switchPlayer(self):
        self.turn = -self.turn

    # Validate if input is within board limits and cell is empty (0)
    def validateEntry(self, row, col):
        return 0 <= row < 3 and 0 <= col < 3 and self.board.c[row][col] == 0

    # Check if the board is full (no empty cells)
    def checkFull(self):
        return all(cell != 0 for row in self.board.c for cell in row)

    # Check if the current player has won the game
    def checkWin(self):
        c = self.board.c
        return any(all(c[i][j] == self.turn for j in range(3)) for i in range(3)) or \
               any(all(c[i][j] == self.turn for i in range(3)) for j in range(3)) or \
               all(c[i][i] == self.turn for i in range(3)) or \
               all(c[i][2 - i] == self.turn for i in range(3))

    # Check if the game has ended in a win or draw
    def checkEnd(self):
        return self.checkWin() or self.checkFull()

    # Get the predicted move from the model
    def get_model_move(self):
        board_state = self.board.to_flat_list()
        prediction = int(self.model.predict([board_state])[0])
        row, col = divmod(prediction, 3)
        if self.board.c[row][col] == 0:
            return row, col
        else:
            # Choose a random valid move if predicted cell is occupied
            available_moves = [(i, j) for i in range(3) for j in range(3) if self.board.c[i][j] == 0]
            return random.choice(available_moves)

    # Main game loop
    def playGame(self):
        while True:
            self.board.printBoard()
            player_symbol = 'X' if self.turn == 1 else 'O'
            print(f"{player_symbol}'s turn.")

            # Player X (Human)
            if self.turn == 1:
                while True:
                    try:
                        move = input("Enter row and column separated by a comma (e.g., 1,2): ")
                        row, col = map(int, move.split(','))
                        if self.validateEntry(row, col):
                            self.board.update(row, col, self.turn)
                            break
                        else:
                            print("Invalid move. Try again.")
                    except ValueError:
                        print("Invalid input format. Enter row and column as numbers separated by a comma.")
            
            # Player O (Model)
            else:
                print("Model is making a move...")
                row, col = self.get_model_move()
                self.board.update(row, col, self.turn)

            # Check for game end condition
            if self.checkEnd():
                self.board.printBoard()
                if self.checkWin():
                    print(f"{player_symbol} IS THE WINNER!")
                else:
                    print("DRAW! NOBODY WINS!")
                break  # End the game

            # Switch turn
            self.switchPlayer()

# Main function to start the game
def main():
    while True:
        game = Game()
        game.playGame()
        if input("Play another game? (Y/y for yes): ").lower() != 'y':
            print("Thank you for playing!")
            break

if __name__ == "__main__":
    main()
