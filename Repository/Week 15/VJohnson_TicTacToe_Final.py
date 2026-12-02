# File Encoding: This file is intentionally saved as UTF-8 with BOM due to the use of unicode characters
import math # we use math.floor to determine the row of the matrix.
class TheGame():
    def __init__(self):
        self._createBoard(3,3)
        self._createPlayers()
    
    def _createBoard(self, rows: int, cols: int) -> None:
        self.rows = rows# We need to know the number of rows for printing the board but not cols, so we're not storing it as a variable.
        # There is an outer loop running on the row counter, for each, an inner loop runs on the col counter. 
        # The number that gets placed into the cell is the current row being iterated times the total number of cols plus the current column being iterated plus 1 (this begins at 0)
        # https://docs.python.org/3/tutorial/datastructures.html#tut-listcomps
        # cols = [0, 1, 2]
        # rows = [0, 1, 2]
        # row = 0 (First Iteration of the outer loop)
            # Inner loop runs
            # values: 0*3+0+1 = 1, 0*3+1+1 = 2, 0*3+2+1 = 3
        # row = 1
            # values: 1*3+0+1 = 4, 1*3+1+1 = 5, 1*3+0+1 = 6
        # row = 3
            # values: 2*3+0+1 = 7, 2*3+1+1 = 8, 2*3+0+1 = 9
        self.board = [[(row * cols + col + 1) for col in range(cols)] for row in range(rows)]

    def _createPlayers(self) -> None:
        self.players = { # Create a dictonary holding Player 1 and Player 2
            "Player1" : "",
            "Player2" : "",
        }
        if self._playerSelectionInput() == 0:# Ask Player 1 what symbol they want, then give player 2 the other symbol.
            self.players["Player1"] = "X"
            self.players["Player2"] = "O"
        else:
            self.players["Player1"] = "O"
            self.players["Player2"] = "X"
        # We can now access the players symbols with self.players[player] where player equals "Player1" or "Player2"

    def mapBoard(self,value: int) -> tuple:# Returns the [X,Y] of the input number
        return (math.floor((value-1) / 3),(value-1) % 3)
    
    def setCell(self,cell: tuple,sym: str) -> None:# Method to set cell internally
        self.board[cell[0]][cell[1]] = sym

    def checkCell(self,cell: tuple) -> bool:
        # isint attempts to convert the contents of the cell to an integer, if it can be, it is a number (True, Empty Cell) and not a player symbol (False, Occupied cell)
        if isInt(self.board[cell[0]][cell[1]]) is False:
            return False
        else:
            return True

    def displayBoard(self) -> None:# iterate through the current rows and print the values
        # https://en.wikipedia.org/wiki/Box-drawing_characters
        print("├────────────────────────────────────────┤")
        print("├────────────────────────────────────────┤")
        print("│              ┏━━━┳━━━┳━━━┓             │")
        for row in range(self.rows):
            print("│              ┃",self.board[row][0],"┃", self.board[row][1], "┃",self.board[row][2],"┃             │")
            if row != (self.rows - 1):# Print a divider between the first and 2nd
                print("│              ┣━━━╋━━━╋━━━┫             │")
        print("│              ┗━━━┻━━━┻━━━┛             │")
        print("├────────────────────────────────────────┤")

    # Exit code: 84 (Why 84? https://youtu.be/bNulp6cDqUU?t=648 Just a reference to this Super Mario glitch.)
    def _isSelectionValid(self,value: str) -> int | None:
        # Helper function to verify players input for selecting symbol.
        # Helper to _playerSelectionInput()
        # They can only enter a symbol and we should not terminate the script if they mistakenly enter something else
        if value.lower() == "x":
            return 0
        if value.lower() == "o":
            return 1
        elif value.lower() == "quit":
            return 84
        else:
            return None

    def _isTurnValid(self,value: str) -> int | None:# Helper function to verify players input for their turn.
        # Helper to _playerTurnInput()
        # They can only enter a digit and we should not terminate the script if they mistakenly enter something else
        if isInt(value) is True and value != "0":
            return int(value)
        elif value.lower() == "quit":
            return 84
        else:
            return None

    def _playerSelectionInput(self) -> int:# Input loop, checks if the input is valid and prevents the script from breaking on invalid inputs.
        while True:
            print("├────────────────────────────────────────┤")
            print("│                Player 1!               │")
            print("│           Choose your symbol!          │")
            print("├────────────────────────────────────────┤")
            sym = self._isSelectionValid(input("│                 X or O                 │> "))
            if sym == 0 or sym == 1:
                return sym
            elif sym == 84:
                closeGame()
            else:
                print('│          You must enter X or O         │')

    def _playerTurnInput(self) -> int:# Input loop, checks if the input is valid and prevents the script from breaking on invalid inputs.
        while True:
            move = self._isTurnValid(input("│           Select 1 through 9           │> "))
            if move == 84:
                closeGame()
            elif move is None:
                print('│     You must enter between 1 and 9     │')
            else:
                return move

    def checkBoard(self) -> int | None:# Checks the combinations of coordinates to see if they're all the same symbol. 
        # If a winner is found, the winning player will be returned, otherwise, nothing will be returned
        WinningCombinations = [ # A combination is a list of 3 symbols as they appear on the board
            # What this is doing is sectioning the board into discrete lists of rows, columns and diags, querying the actual board for its contents. 
            # We want to overwrite this list with the current configuration every time we check. 
            # Rows
            [self.board[0][0],self.board[0][1],self.board[0][2]],
            [self.board[1][0],self.board[1][1],self.board[1][2]],
            [self.board[2][0],self.board[2][1],self.board[2][2]],
            # Columns
            [self.board[0][0],self.board[1][0],self.board[2][0]],
            [self.board[0][1],self.board[1][1],self.board[2][1]],
            [self.board[0][2],self.board[1][2],self.board[2][2]],
            # Diagonals
            [self.board[0][0],self.board[1][1],self.board[2][2]],
            [self.board[0][2],self.board[1][1],self.board[2][0]]
        ]
        # Current player symbols are found in self.players
        syms = [self.players["Player1"],self.players["Player2"]]
        for combination in WinningCombinations:# Each element in WinningCombinations is a list, so we need to do this for each one
            # List Comprehension: Iterates through each element in each combination list, returning true if equal to syms[0], then all function returns true if all elements in the list are true.
            if all(ele == syms[0] for ele in combination) is True:# If the returned symbol is sym[0]("Player1"), its player 1s victory. This means we don't have to care what symbol they actually are.
                return 1
            elif all(ele == syms[1] for ele in combination) is True:
                return 2
        
    def playerMove(self,sym: str) -> None:
        while True:
            self.displayBoard() # Print the current board at the start of the turn
            # cell is a tuple containing 2 numbers, the x and y coordinate of the corresponding matrix
            # _playerTurnInput sanitizes input and returns 1-9, as an int, to mapBoard
            # mapBoard returns the row and col as a tuple.
            cell = self.mapBoard(self._playerTurnInput())
            # Check the board, if it's a digit then it has not been played yet
            if self.checkCell(cell) is False:
                # This space has been changed to a player symbol, and is inaccessible
                print("│    You must select a numbered space    │")
            else:
                self.setCell(cell,sym) # change the referenced cell in the matrix to the players symbol
                break

def closeGame() -> None:
    print("├────────────────────────────────────────┤")
    print("│                                        │")
    print("│           Thanks for playing!          │")
    print("│                                        │")
    print("├────────────────────────────────────────┤")
    input("│          Press enter to close!         │>")
    print("└────────────────────────────────────────┘")
    exit()

def splashScreen() -> None:
    # Display a welcome message, the rules, and prompt to continue before starting the game
    print("┌───┬────────────────────────────────┬───┐")
    print("│   │      Welcome to Tic-Tac-Toe!   │   │")
    print("│   │                                │   │")
    print("│   │        By Vanessa Johnson      │   │")
    print("│   │             CS1101             │   │")
    print("│   │      The rules are simple:     │   │")
    print("│   │       Players take turns       │   │")
    print("│   │    choosing available spaces   │   │")
    print("│   │ until either a winner is found │   │")
    print("│   │ or all spaces have been filled │   │")
    print("│   │ A winner is determined if all  │   │")
    print("│   │   tiles in a row, column, or   │   │")
    print("│   │  diagonal are the same symbol  │   │")
    print("│   │                                │   │")
    print("│   │  You may type quit at any time │   │")
    print("│   │       to exit the program      │   │")
    print("├───┴────────────────────────────────┴───┤")
    input("│          Press enter to begin!         │>")

def playAgainInput() -> int:
    while True:# Input loop, checks if the input is valid and prevents the script from breaking on invalid inputs.
        confirm = isAgainValid(input("│               Play again?              │> "))
        if confirm == 1:
            return confirm
        elif confirm == 84:
            return 84
        else: 
            print('│        You must enter yes or no        │')

def isAgainValid(value: str) -> int | None:# Helper to playAgainInput()
    if value.lower() == "yes": 
        return 1
    elif value.lower() == "quit" or value.lower() == "no":
        return 84
    else:
        return None

def isInt(value) -> bool:
    try:
        int(value)
    except ValueError:
        return False
    else:
        return True

def gameLoop() -> bool:# The main game loop
    game = TheGame()
    turn = 1# Start on an odd turn (Player 1)
    while turn <= 9:# While the game is active
        if turn % 2 == 0:# Player 2 turn
            print(f"│            Player 2 ({game.players["Player2"]}) turn           │")
            sym = game.players["Player2"]
        else:# Player 1 turn
            print(f"│            Player 1 ({game.players["Player1"]}) turn           │")
            sym = game.players["Player1"]
        game.playerMove(sym) # check the board for a winning configuration
        result = game.checkBoard()
        if result == 1:# checkBoard returned a winner
            print(f"│           Winner is Player 1           │")
            game.displayBoard()
            break
        elif result == 2:
            print(f"│           Winner is Player 2           │")
            game.displayBoard()
            break
        else:# No winner found, continue the game
            turn = turn + 1
    else:# 9 turns have commenced without a winner, the game is a draw
        game.displayBoard()
        print("│            No winner found!            │")
    if playAgainInput() == 1:# the game is over, ask to play again
        # if this function returns true, the while loop will 'continue' to its next iteration, which starts the gameloop again. 
        return True
    else:# if false it stops executing the loop and moves to closeGame()
        return False

def main() -> None:
    splashScreen()
    while gameLoop() is True:
        continue
    closeGame()

main()