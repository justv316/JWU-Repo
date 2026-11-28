# Basically what we want to do is have the player input a number from 1 to 9, and then check if that space is available, and then write the players symbol to that space.
# After each turn, we display the board, and check for winning combination
# Things that can end the game: Player types 'quit', turn is greater than 9, a winning combination is found. 

# File Encoding: This file is intentionally saved as UTF-8 with BOM due to the use of unicode characters

# BUGS
# Turn incorrectly increments when player attempts to select a tile thats been filled - probably fixed
# playagain does not do anything - resolved

# we use regex for input matching because we want to utilize case-insensitive matching.
import re
import math

class GameBoard():
    def __init__(self):
        self.createBoard()

    def createBoard(self):
        self.rows, self.cols = 3, 3
        # iterates through each column and creates rows as independent objects
        # cells can be referenced by indexing board
        # example board[0][0] represents the cell in the top left, board[2][2] represents the cell in the bottom right.
        # This is list comprehension [expression for item in iterable] for item in iterable 
        self.board = [[str(" ") for _ in range(self.cols)] for _ in range(self.rows)]
        # Number each cell 1 through 9
        n = 1
        while n <= 9:
            for row in range(self.rows):
                for col in range(self.cols):
                    # Input is in string, so we're going to make the entries in the grid strings. 
                    # We perform string functions, and we will also be changing the number to a symbol
                    # List Comprehension does not work under a while loop. itertools offers a solution, but this is fine.
                    self.board[row][col] = str(n)
                    n = n + 1
            
    def mapBoard(self,value):
        # Players will call the numbered cell which correlates to a location in the matrix.
        # Will modify value in self.board[x][y]
        # Feedback from Natalie: We can use math to perform this mapping
        # Accessing 2d matrixes is a common problem
        # The row of any particular numbered cell can be determined by taking the floor of 
        # dividing the input by the number of rows
        # row = math.floor(i / r)
        # Column is determined with the modulo
        # col = i % 3
        return (math.floor((value-1) / 3),(value-1) % 3)

    def displayBoard(self):
        # iterate through the current rows and print the values
        # Put the board in a nice little box
        # I prefer to use box drawing characters
        # https://en.wikipedia.org/wiki/Box-drawing_characters
        # Resisting the urge to transpose my powershell program that builds boxes, we're just going to do this one manually.
        print("├────────────────────────────────────────┤")
        print("├────────────────────────────────────────┤")
        print("│              ┏━━━┳━━━┳━━━┓             │")
        for row in range(self.rows):
            print("│              ┃",self.board[row][0],"┃", self.board[row][1], "┃",self.board[row][2],"┃             │")
            if row != (self.rows - 1):
                # Print a pretty divider between the first and second rows
                print("│              ┣━━━╋━━━╋━━━┫             │")
        print("│              ┗━━━┻━━━┻━━━┛             │")
        print("├────────────────────────────────────────┤")

class TheGame():
    def __init__(self,board: GameBoard):
        # make the board a part of the game
        self.board = board
        self.splashScreen()
        self.validSet()
        self.createPlayers()
        self.gameLoop()

    def restartGame(self):
        # Skips the splash screen
        self.createPlayers()
        self.gameLoop()

    def validSet(self):
        # Valid selections are the numbers 1-9 as strings. Iterate through the range, converting them to strings, appending them to the valid array
        self.validset = []
        for _ in range(1,10): self.validset.append(str(_))

    def createPlayers(self):
        # Create Player 1 and Player 2
        self.players = {
            "Player1" : " ",
            "Player2" : " ",
        }
        # Ask Player 1 what Symbol they want, then give player 2 the other symbol.
        if re.match(r"x",self.playerSelectionInput(),re.IGNORECASE):
            self.players["Player1"] = "X"
            self.players["Player2"] = "O"
        else:
            self.players["Player1"] = "O"
            self.players["Player2"] = "X"
        # We can now access the players symbols with self.players[player] where player equals "Player1" or "Player2"

    def isaValid(self,value):
        # Helper function to verify players input for selecting symbol.
        # Helper to playerSelectionInput()
        # They can only enter a symbol and we should not terminate the script if they mistakenly enter something else
        if re.match(r"x",value,re.IGNORECASE):
            return "X"
        elif re.match(r"o",value,re.IGNORECASE):
            return "O"
        elif re.match(r"quit",value,re.IGNORECASE):
            return "Q"
        else:
            return None

    def isbValid(self,value):
        # Helper function to verify players input for their turn.
        # Helper to playerTurnInput()
        # They can only enter a digit and we should not terminate the script if they mistakenly enter something else
        if value in self.validset:
            return value
        elif re.match(r"quit",value,re.IGNORECASE):
            return "Q"
        else:
            return None

    def iscValid(self,value):
        # Helper function to verify if players would like to play again
        # Helper to playAgainInput()
        if re.match(r"yes",value,re.IGNORECASE):
            return "Y"
        elif re.match(r"no|quit",value,re.IGNORECASE):
            return "Q"
        else:
            return None

    def playerSelectionInput(self):
        # Input loop, checks if the input is valid and prevents the script from breaking on invalid inputs.
        while True:
            print("├────────────────────────────────────────┤")
            print("│                Player 1!               │")
            print("│           Choose your symbol!          │")
            print("│    You must select a numbered space    │")
            print("├────────────────────────────────────────┤")
            sym = self.isaValid(str(input("│                 X or O                 │> ")))
            if sym == "X" or sym == "O":
                return sym
            elif sym == "Q":
                self.closeGame()
            else:
                print('│          You must enter X or O         │')

    def playerTurnInput(self):
        # Input loop, checks if the input is valid and prevents the script from breaking on invalid inputs.
        while True:
            move = self.isbValid(input("│           Select 1 through 9           │> "))
            if move  == "Q":
                self.closeGame()
            elif move is None: 
                print('│     You must enter between 1 and 9     │')
            else:
                return int(move)

    def playAgainInput(self):
        # Input loop, checks if the input is valid and prevents the script from breaking on invalid inputs.
        while True:
            confirm = self.iscValid(str(input("│               Play again?              │> ")))
            if confirm == "Y":
                return confirm
            elif confirm == "Q":
                self.closeGame()
            else: 
                print('│        You must enter yes or no        │')

    def checkBoard(self):
        # Checks the combinations of coordinates to see if they're all the same symbol. 
        # If a winner is found, the winning player will be returned, otherwise, nothing will be returned
        # Define the Winning Combinations
        WinningCombinations = [
            # What this is actually doing is sectioning the board into discrete lists of rows, columns and diags, querying the actual board for its contents. 
            # This is why we do this when we check for winners, we want to overwrite this list with the current configuration every time we check. 
            # Rows
            [self.board.board[0][0],self.board.board[0][1],self.board.board[0][2]],
            [self.board.board[1][0],self.board.board[1][1],self.board.board[1][2]],
            [self.board.board[2][0],self.board.board[2][1],self.board.board[2][2]],
            # Columns
            [self.board.board[0][0],self.board.board[1][0],self.board.board[2][0]],
            [self.board.board[0][1],self.board.board[1][1],self.board.board[2][1]],
            [self.board.board[0][2],self.board.board[1][2],self.board.board[2][2]],
            # Diagonals
            [self.board.board[0][0],self.board.board[1][1],self.board.board[2][2]],
            [self.board.board[0][2],self.board.board[1][1],self.board.board[2][0]]
        ]
        # A combination is a list of 3 symbols as they appear on the board
        # Current player symbols are found in self.players
        # If the returned symbol is sym1, its player 1s victory. This means we don't have to care what symbol they actually are.
        syms = [self.players["Player1"],self.players["Player2"]]
        for combination in WinningCombinations:
            # Each element in WinningCombinations is a list, so we need to do this for each one
            # List Comprehension: Iterates through each element in each combination list, returning true if equal to syms[0], then all function returns true if all elements in the list are true.
            if all(ele == syms[0] for ele in combination) is True:
                return "p1"
            elif all(ele == syms[1] for ele in combination) is True:
                return "p2"

    def playerMove(self,sym):
        while True:
            # Print the current board at the start of the turn
            self.board.displayBoard()
            # cell is a tuple containing 2 numbers, the x and y coordinate of the corresponding matrix
            # Youre working on this
            cell = self.board.mapBoard(self.playerTurnInput())
            # Check the board, if it's a digit then it has not been played yet
            if self.board.board[cell[0]][cell[1]].isdigit() is False:
                # This space has been changed to a player symbol, and is inaccessible
                print("│    You must select a numbered space    │")
            else:
                # change the referenced cell in the matrix to the players symbol
                # We change the cell in the board with the active player symbol 
                self.board.board[cell[0]][cell[1]] = sym
                return

    def splashScreen(self):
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

    def closeGame(self):
        print("├────────────────────────────────────────┤")
        print("│                                        │")
        print("│           Thanks for playing!          │")
        print("│                                        │")
        print("├────────────────────────────────────────┤")
        input("│          Press enter to close!         │>")
        print("└────────────────────────────────────────┘")
        exit()

    def gameLoop(self):
        # The main game loop
        # Start on an odd turn (Player 1)
        turn = 1
        # While the game is active
        while turn <= 9:
            if turn % 2 == 0:
                # Player 2 turn
                print(f"│            Player 2 ({self.players["Player2"]}) turn           │")
                sym = self.players["Player2"]
            else:
                # Player 1 turn
                print(f"│            Player 1 ({self.players["Player1"]}) turn           │")
                sym = self.players["Player1"]
            self.playerMove(sym)
            # check the board for a winning configuration
            result = self.checkBoard()
            if result == "p1":
                # Checkboard returned a winner
                print(f"│           Winner is Player 1           │")
                self.board.displayBoard()
                break
            elif result == "p2":
                print(f"│           Winner is Player 2           │")
                self.board.displayBoard()
                break
            else:
                # No winner found, continue the game
                turn = turn + 1
        else:
            # 9 turns have commenced without a winner, the game is a draw
            self.board.displayBoard()
            print("│            No winner found!            │")
        if self.playAgainInput() == "Y":
            self.restartGame()

def main():
    # create the game with the board
    TheGame(GameBoard())

main()