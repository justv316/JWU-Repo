import math

class TheGame():
    def __init__(self):
        self._createBoard(3,3)
        self._createPlayers()
    
    def _createBoard(self, rows: int, cols: int) -> None:
        self.rows = rows
        self.board = [[(row * cols + col + 1) for col in range(cols)] for row in range(rows)]

    def _createPlayers(self) -> None:
        self.players = {
            "Player1" : "",
            "Player2" : "",
        }
        if self._playerSelectionInput() == 0:
            self.players["Player1"] = "X"
            self.players["Player2"] = "O"
        else:
            self.players["Player1"] = "O"
            self.players["Player2"] = "X"

    def mapBoard(self,value: int) -> tuple:
        return (math.floor((value-1) / 3),(value-1) % 3)
    
    def setCell(self,cell: tuple,sym: str) -> None:
        self.board[cell[0]][cell[1]] = sym

    def checkCell(self,cell: tuple) -> bool:
        if isInt(self.board[cell[0]][cell[1]]) is False:
            return False
        else:
            return True

    def displayBoard(self) -> None:
        print("├────────────────────────────────────────┤")
        print("├────────────────────────────────────────┤")
        print("│              ┏━━━┳━━━┳━━━┓             │")
        for row in range(self.rows):
            print("│              ┃",self.board[row][0],"┃", self.board[row][1], "┃",self.board[row][2],"┃             │")
            if row != (self.rows - 1):
                print("│              ┣━━━╋━━━╋━━━┫             │")
        print("│              ┗━━━┻━━━┻━━━┛             │")
        print("├────────────────────────────────────────┤")

    def _isSelectionValid(self,value: str) -> int | None:
        if value.lower() == "x":
            return 0
        if value.lower() == "o":
            return 1
        elif value.lower() == "quit":
            return 84
        else:
            return None

    def _isTurnValid(self,value: str) -> int | None:
        if isInt(value) is True and value != "0":
            return int(value)
        elif value.lower() == "quit":
            return 84
        else:
            return None

    def _playerSelectionInput(self) -> int:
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

    def _playerTurnInput(self) -> int:
        while True:
            move = self._isTurnValid(input("│           Select 1 through 9           │> "))
            if move == 84:
                closeGame()
            elif move is None:
                print('│     You must enter between 1 and 9     │')
            else:
                return move

    def checkBoard(self) -> int | None:
        WinningCombinations = [
            [self.board[0][0],self.board[0][1],self.board[0][2]],
            [self.board[1][0],self.board[1][1],self.board[1][2]],
            [self.board[2][0],self.board[2][1],self.board[2][2]],
            [self.board[0][0],self.board[1][0],self.board[2][0]],
            [self.board[0][1],self.board[1][1],self.board[2][1]],
            [self.board[0][2],self.board[1][2],self.board[2][2]],
            [self.board[0][0],self.board[1][1],self.board[2][2]],
            [self.board[0][2],self.board[1][1],self.board[2][0]]
        ]
        syms = [self.players["Player1"],self.players["Player2"]]
        for combination in WinningCombinations:
            if all(ele == syms[0] for ele in combination) is True:
                return 1
            elif all(ele == syms[1] for ele in combination) is True:
                return 2
        
    def playerMove(self,sym: str) -> None:
        while True:
            self.displayBoard()
            cell = self.mapBoard(self._playerTurnInput())
            if self.checkCell(cell) is False:
                print("│    You must select a numbered space    │")
            else:
                self.setCell(cell,sym)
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
    while True:
        confirm = isAgainValid(input("│               Play again?              │> "))
        if confirm == 1:
            return confirm
        elif confirm == 84:
            return 84
        else: 
            print('│        You must enter yes or no        │')

def isAgainValid(value: str) -> int | None:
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

def gameLoop() -> bool:
    game = TheGame()
    turn = 1
    while turn <= 9:
        if turn % 2 == 0:
            print(f"│            Player 2 ({game.players["Player2"]}) turn           │")
            sym = game.players["Player2"]
        else:
            print(f"│            Player 1 ({game.players["Player1"]}) turn           │")
            sym = game.players["Player1"]
        game.playerMove(sym)
        result = game.checkBoard()
        if result == 1:
            print(f"│           Winner is Player 1           │")
            game.displayBoard()
            break
        elif result == 2:
            print(f"│           Winner is Player 2           │")
            game.displayBoard()
            break
        else:
            turn = turn + 1
    else:
        game.displayBoard()
        print("│            No winner found!            │")
    if playAgainInput() == 1:
        return True
    else: 
        return False

def main() -> None:
    splashScreen()
    while gameLoop() is True:
        continue
    closeGame()

main()