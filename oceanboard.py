from board import Board
from ship import Ship
from letter import Letter

'''
The Ocean Board is the portion of the Battleship Unit that holds
ships that the player had placed and keeps track of hits upon each
ship that the opponent has guessed correctly.
'''
class OceanBoard(Board):

    def __init__(self, rsize: int, csize: int):
        super().__init__(rsize,csize)
        # TODO
        self.ships = []

    def resetShips(self):
        self.ships = []

    # return False if ship could not be placed at r, c
    #    either r, c are illegal
    #    or ship is too big to be placed there
    #    or another ship is already there
    # Modify 'ship' with the given (r, c) and orientation
    # Add 'ship' to the the OceanBoard's list of 'ships' if placed successfully
    def placeShip(self, ship: Ship, r: int, c: int, orientation: str) -> bool:
        if (c < 0) | (r < 0):
            return False
        elif orientation == 'h':
            if c < (self.colSize() - (ship.getSize()-1)):       
                ch = ship.getType()[0]                     # gets the first character of ship name
                sZize = ship.getSize()
                for i in range(sZize):
                    if self.getPiece(r,(c+i)) != None:
                        return False
                for i in range(sZize):
                    self.putPiece(Letter(ch, "green"),r,(c+i))          # Mark the Board with a green letter
                ship.setLocation(r,c)                                   # Sets location and horizontal
                ship.setHorizontal(True)
                self.ships.append(ship)                                 # Adds to list of ships  
                return True
            else:
                return False
        else:                                                           # If it is verticle
            if (r < self.rowSize() - (ship.getSize()-1)):              
                ch = ship.getType()[0]
                sZize = ship.getSize()
                for i in range(sZize):
                    if self.getPiece((r+i),c) != None:
                        return False
                for i in range(sZize):
                    self.putPiece(Letter(ch, "green"),(r+i),c)
                ship.setLocation(r,c)                                   # Set location and verticle
                ship.setHorizontal(False)                          
                self.ships.append(ship)
                return True 
            else:
                return False                                            # Returns if the ship was able to be placed


    # are all 'ships' in the OceanBoard sunk?
    def allShipsSunk(self):                                    
        count = 0
        for s in self.ships:
            if s.isSunk():
                count = count + 1
        if count == len(self.ships):            # Checking if all the ships in the list are sunk
            return True
        else:
            return False

if __name__ == "__main__":
    ocean = OceanBoard(10, 10)
    print(ocean)

    carrier = Ship('Carrier', 5)
    print(carrier)

    placed = ocean.placeShip(carrier, 1, 1, 'h')
    print(placed)

    r, c = carrier.getLocation() 
    print(r,c)

    horizontal = carrier.isHorizontal() 
    print(horizontal)

    placed = ocean.placeShip(Ship('Battleship', 4), 0, 1, 'v')
    print(placed)



