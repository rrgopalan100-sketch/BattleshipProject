from battleshipplayer import BattleshipPlayer
from letter import Letter
import subprocess

'''
Display - a class that handles the display of the Battleship game. It handles
all the printing and inputing for the game. It has some methods that help
move the cursor around for a more pleasant user game experience.
'''
class Display:

    #### DO NOT MODIFY LINES BELOW ####
    # move to 1, 1
    def home(self) -> None:
        print(u'\u001b[H', end='')

    # move cursor to line, col
    def moveTo(self, line, col) -> None:
        print(u'\u001b[' + f"{line};{col}H", end='')

    # move cursor to column col 
    def moveToColumn(self, col) -> None:
        print(u'\u001b[' + f"{col}G", end='')

    # clear to the end of line (keeping cursor at the current position)
    def clearToEndOfLine(self) -> None:
        print(u'\u001b[K', end='')

    # clear to the end of screen (keeping cursor at the current position)
    def clearToEndOfScreen(self) -> None:
        print(u'\u001b[J', end='')

    # clear screen and move to top left (1,1) of screen
    def clearScreen(self) -> None:
        self.home()
        self.clearToEndOfScreen()

    # return the proper column position for player X
    def playerColumn(self, playerNum: int) -> str:
        if playerNum== 2:
            column = 76
        else:
            column = 0
        return column

    # display message for player X
    def message(self, msg: str, playerNum = 1) -> None:
        self.moveToColumn(self.playerColumn(playerNum))
        print(msg)

    # ask for input from player X
    def ask(self, msg: str, playerNum = 1) -> str:
        self.moveToColumn(self.playerColumn(playerNum))
        return input(msg)

    def newLine(self):
        print()
    #### DO NOT MODIFY LINES ABOVE ####

    #### MODIFY BELOW ####
    # display the Ocean board of the player
    def displayOcean(self, player) -> None:
        print("{}'s Battleship Unit Ocean".format(player.getName()))
        rsize = player.ocean.rowSize()
        csize = player.ocean.colSize()
        print('  ', end='')
        for x in range(1,csize+1):
            print(x, end=' ')
        print()
        for i in range(0,csize):
            print(chr(i + ord('a')), end='')   
            for j in range(0,rsize):
                p_ocean = player.getOcean()
                thePiece = p_ocean.getPiece(i,j)
                if thePiece == None:    
                    print(" .", end='')
                else:
                    print(" {}".format(thePiece), end='')
            print()


    # display both player 1 and player 2 ocean & target units
    def displayUnits(self, p1, p2) -> None:
        self.newLine()
        print("{}'s Battleship Unit".format(p1.getName()),end='')
        self.moveToColumn(self.playerColumn(2))
        print("{}'s Battleship Unit".format(p2.getName()))
        self.moveToColumn(3)
        print("Ocean", end='')
        self.moveToColumn(3 + 27)
        print("Target", end='')
        self.moveToColumn(self.playerColumn(2)+3)
        print("Ocean", end='')
        self.moveToColumn(self.playerColumn(2)+3+27)
        print("Target")
        csize1 = p1.ocean.colSize()
        self.moveToColumn(3)
        for i in range(1,csize1 + 1):
            print(i, end=' ')
        self.moveToColumn(3 + 27)
        for i in range(1,csize1 + 1):
            print(i, end=' ')
        self.moveToColumn(self.playerColumn(2) + 3)
        for i in range(1,csize1 + 1):
            print(i, end=' ')
        self.moveToColumn(self.playerColumn(2)+ 3 + 27)
        for i in range(1,csize1 + 1):
            print(i, end=' ')
        self.newLine()

        for r in range(p1.ocean.rowSize()):
            # Player 1
            print(chr(r + ord('a')), end='')
            for c in range(p1.ocean.colSize()):
                thePiece = p1.ocean.getPiece(r,c)
                if thePiece != None :
                    print(" {}".format(thePiece), end='')
                else:
                    print(" .",end="")
            self.moveToColumn(3 + 25)
            print(chr(r + ord('a')), end='')
            for c in range(p1.target.colSize()):
                thePiece = p1.target.getPiece(r,c)
                if thePiece != None :
                    print(" {}".format(thePiece), end='')
                else:
                    print(" .",end="")

            # Player 2
            self.moveToColumn(self.playerColumn(2)+ 1)
            print(chr(r + ord('a')), end='')
            for c in range(p2.ocean.colSize()):
                thePiece = p2.ocean.getPiece(r,c)
                if thePiece != None :
                    print(" {}".format(thePiece), end='')
                else:
                    print(" .",end="")
            self.moveToColumn(self.playerColumn(2)+ 3 + 25)
            print(chr(r + ord('a')), end='')
            for c in range(p2.target.colSize()):
                thePiece = p2.target.getPiece(r,c)
                if thePiece != None :
                    print(" {}".format(thePiece), end='')
                else:
                    print(" .",end="") 
            print()
        self.newLine()


        
# Test Code
if __name__ == "__main__":
    from ship import Ship
    print("****************** Start Display  **********************")
    d = Display()
    p1 = BattleshipPlayer("Mark")
    p1.placeShip(Ship("Carrier", 5), 'a1', 'h')
    # RG: d.displayOcean(p1)
    p2 = BattleshipPlayer("Steve")
    p2.placeShip(Ship("Battleship", 4), 'a1', 'v')
    # RG: d.displayOcean(p2)
    d.displayUnits(p1, p2)

