from oceanboard import OceanBoard
from targetboard import TargetBoard
from letter import Letter
from ship import Ship

class BattleshipPlayer:

    '''
    Models the Battleship Player
      player = Battleship("Joe")    # default 10x10 board

    State Variables
      name (str) - the name of the player
      score (int) - the score of the player
      ocean (OceanBoard) - the board which contains all of the ships
      target (TargetBoard) - the board whih contains all the shots made
    '''
                             # optional parameters default is 10x10
    def __init__(self, name: str, rsize=10, csize=10):
        self.name = name
        self.score = 0

        self.ocean = OceanBoard(rsize, csize)
        self.target = TargetBoard(rsize, csize)

    def getName(self) -> str:
        return self.name

    def getOcean(self) -> OceanBoard:
        return self.ocean

    def getTarget(self) -> TargetBoard:
        return self.target

    def getScore(self) -> int:
        return self.score
    
    ### DO NOT MODIFY ABOVE METHODS ###

    #### MODIFY BELOW ####
    ### Add the following methods below and any others you may find useful ###

    '''
    loc: grid location like 'a1' or 'j10'
    orientation: 'h' or 'v' for horizontal or vertical
    return: True if ship was successfully placed
    '''
    def placeShip(self, ship: Ship, loc: str, orientation: str) -> bool:
        # Done
        #  check if loc or ori is empty, return false
        # strip both
        # check if ori is h or v, return False if not
        # print(loc)
        # print(orientation)
        loc = loc.strip()
        ori = orientation.strip()
        
        r = ord(loc[0]) - ord('a')                  
        if len(loc) == 3:
            c = 9
        else: 
            c = ord(loc[1]) - ord('1')
        return self.ocean.placeShip(ship, r, c, ori)


    def shipAt(self, r, c):
        # Done
        for ship in self.ocean.ships:
            (sr,sc) = ship.getLocation()
            if ship.isHorizontal():
                for i in range(ship.getSize()):
                    if (sr, sc+i) == (r, c):
                        return ship
            else:
                for i in range(ship.getSize()):
                    if (sr+i, sc) == (r, c):
                        return ship
        return None

    '''
    Process the shot at (r, c) and return (hit, sunk, name)
      - Determine if there is a hit
      - Check if the ship is sunk
      - Get the name of the ship (if there is a hit)
      - Mark the ship as being hit
    '''

    def shotAt(self, r: int, c: int) -> bool:
        # Done
        ship = self.shipAt(r,c)
        if ship == None:
            return (False, False, "")
        else:
            ship.markHitAt(r, c)
            ch = ship.getType()[0]
            sName = ship.getType() 
            shipSunk = ship.isSunk()
            # Need to mark on board
            self.ocean.putPiece(Letter(ch, "red"),r,c)       # Marks hit on oceanBoard
            return (True, shipSunk, sName)

    def markTargetHit(self, r: int, c: int) -> None:
        # Done
        self.target.markHit(r,c)
        

    def markTargetMiss(self, r: int, c: int) -> None:
        # Done
        self.target.markMiss(r,c)

    def allShipsSunk(self):
        # Done
        return self.ocean.allShipsSunk()

    '''
    Resets both the ocean and target board so that game could
    be restarted
    '''
    def resetUnit(self) -> None:
        # Done
        self.ocean.resetBoard()
        self.target.resetBoard()        # Resets the board and list of ships
        self.ocean.resetShips()

        

    '''
    Adds num to the score
    '''
    def updateScore(self, num: int) -> None:
        # Done
        self.score = self.getScore() + num

if __name__ == "__main__":
    print('****************** Start BattleshipPlayer  **********************')
    player = BattleshipPlayer("Mark", 10, 10) 
    player.placeShip(Ship("Carrier", 5), "a1", "v")
    print(player.getName())
    ship = player.shipAt(1, 1)
    print(ship)
    ship = player.shipAt(0, 0)
    print(ship)
    print(ship.getType(), ship.getSize(), ship.getLocation())
    (hit, sunk, name) = player.shotAt(0, 0)
    (hit, sunk, name) = player.shotAt(1, 0)
    (hit, sunk, name) = player.shotAt(2, 0)
    (hit, sunk, name) = player.shotAt(3, 0)
    print(hit, sunk, name)

    (hit, sunk, name) = player.shotAt(4, 0)
    print(hit, sunk, name)

    allSunk = player.allShipsSunk()
    print(allSunk)