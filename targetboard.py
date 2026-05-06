from board import Board
from letter import Letter

#=============================================================================
# Battleship Target Board - this is the vertical board in the Battleship
# game that tracks hits and misses. In the game, when the player guesses and
# hits, a red peg is placed at the coordinate. If it misses, a white peg
# is placed at the coordinate.
# 
# Methods
#    markHit(r, c) - place a "red peg" at (r, c)
#    markMiss(r, c) - place a "white peg" at (r, c)
#    isHit(r, c) - is there a a "red peg" at (r, c)?
#    isEmpty(r, c) - is there any peg at (r, c)?
#=============================================================================
class TargetBoard(Board):

    def __init__(self, rsize: int, csize: int):
        super().__init__(rsize, csize)

    # place a "red peg" at (r, c)
    def markHit(self, r: int, c: int) -> None:
        self.putPiece(Letter("X","red"), r, c)       # Marks board with red peg
        

    # place a "white peg" at (r, c)
    def markMiss(self, r: int, c: int) -> None: 
        self.putPiece(Letter("O","yellow"),r,c)      # Marks board with yellow peg
        
    # is there a "red peg" (a hit) at (r, c)?
    def isHit(self, r: int, c: int) -> bool:
        # Works
        if self.getPiece(r, c) == None:
            return False
        elif self.getPiece(r, c).ch == "X":
            return True
        else:
            return False

    # is there a "red peg" (a hit) at (r, c)?
    def isHitRG(self, r: int, c: int) -> bool:
        if self.getPiece(r, c) == Letter("X","red"):   # Letter("X","red"):
            return True
        else:
            return False

    # is there a any peg at (r, c)?
    def isEmpty(self, r: int, c: int) -> bool:
        if self.getPiece(r,c) == None:              # Determines if there was no hit
            return True
        else:
            return False
        
if __name__ == "__main__":
    target = TargetBoard(10, 10) 
    # target.markHit(3,4) 
    # target.markMiss(5,7)
    # what = target.isEmpty(3, 4) 
    # what = target.isHit(3, 4) 
    # print(what)
    # what = target.isHit(5, 7)

    target.markHit(1,3)
    print(target.isHit(1,3))
