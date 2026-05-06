from battleshipplayer import BattleshipPlayer
from oceanboard import OceanBoard
from ship import Ship
from display import Display
from setting import Setting
from letter import Letter
import time
import random

# SnapShot 1: We are done with TargetBoard, Ship, OceanBoard and half of BattleShip
# Snapshot 2: We are done with TargetBoard, Ship, OceanBoard, BattleShip, half of display and half of game.
# Snapshot 3:

def gridToLoc(grid: str):
    r = ord(grid[0]) - ord('a')
    if len(grid) == 3:                     # Converts string to the grid location to (r,c) - row and column           
        c = 9
    else: 
        c = ord(grid[1]) - ord('1')
    return (r, c)

def legalPlacement(grid: str): 
    if (len(grid) != 2) and (len(grid) != 3):
        return False
    
    letter = grid[0]                                                     # Checks for every case of an illegal placement
    if letter not in ["a","b","c","d","e","f","g","h","i","j"]:
        return False
    
    num = grid[1:]
    if num not in ["1","2","3","4","5","6","7","8","9","10"]:
        return False
    
    return True   

def checkOri(ori: str):
    if (ori != 'h') and (ori != 'v'):                   # Checks that the orientation is either horizontal or verticle
        return False
    else:
        return True

def get_ships_list():
    ships_list = [Ship("Carrier", 5), Ship("Battleship", 4),
                  Ship("Destroyer", 3), Ship("Submarine", 3),         # Returns the ship list and how many ships there are
                  Ship("Patrol Boat",2)]
    ships_list = [Ship("Patrol Boat",2)]
    return ships_list, len(ships_list)


'''
Places the 5 ships onto the Ocean board of 'player'
Creates 5 ships, asks player where it wants them placed, and puts them into
the Ocean board.
'''
def initPlayer(d: Display, player: BattleshipPlayer) -> None:
    count = 0
    (ships_list, len_sl) = get_ships_list()
    while count != len_sl:
        ship = ships_list[count]
        locShip = input("Where should the {} (size {}) be placed {}? ".format(ship.getType(), ship.getSize(), player.getName()))
        locShip = locShip.lower()
                                                                    # Asks where the ships should be placed and makes sure it is valid
        if not legalPlacement(locShip):
            print("Incorrect grid location. Please try again")                     
            continue

        oriShip = input("What orientation (h/v)? ")
        oriShip = oriShip.lower()
                                                                     # Asks for the oreintation and makes sure it is valid
        if not checkOri(oriShip):
            print("Incorrect orientation. Please try again.")
            continue 

        if player.placeShip(ship, locShip, oriShip):
            print("Succesfuly placed! Please place your next Ship.")
            count = count + 1
            d.displayOcean(player)
        else:                                                         # Places the ship and makes sure it is valid
            print("Illegal placement, please try again.")

    
def Init_Random(d: Display, player: BattleshipPlayer) -> None:
    (ships_list, len_sl)=get_ships_list()
    for ship in ships_list:
        valid_placement = False                                        # Computer will randomly selct a location and orientation 
        while not valid_placement:
            row = random.randint(0, 9)                                
            col = random.randint(0, 9)                                 
            orientation = random.choice(['h', 'v'])                    
            locShip = chr(row + ord('a')) + str(col + 1)
            if player.placeShip(ship,locShip,orientation):
                valid_placement = True
                d.displayOcean(player)          
            
'''
playerNumber calls a shot and p1/p2 player units are updated appropriately
return - True if all ships are sunk after the player's shot
'''
def turn(d: Display, p1: BattleshipPlayer, p2: BattleshipPlayer, playerNumber: int, playSpeedgame: bool) -> bool:  
    d.displayUnits(p1,p2)                                #Timer feature and normal are combined as 1
    if playerNumber == 1:
        player = p1
        opponent = p2                          # sets player and opponent to corresponding player number
    else:
        player = p2
        opponent = p1
    
    legalLoc = False
    while legalLoc == False:
        startTime = time.time()
        gShot = d.ask(("{}, what grid location are you shooting at? ").format(player.getName()), playerNumber)  
        gShot = gShot.lower()
        legalLoc = legalPlacement(gShot)                                          # Asks where you want to shoot and if it is legal
        if legalLoc == False:
            d.message(("Incorrect grid location. Please try again"), playerNumber)   # Check illegal placement entry here
                        
    newTime = time.time() - startTime
    maxTime = 10
    (r,c) = gridToLoc(gShot)
    if not player.target.isEmpty(r,c):
        d.message(("You have already shot there, you have lost your turn"), playerNumber)
        return False
    elif (playSpeedgame) and (newTime > maxTime):                # If they are playing speed mode
        d.message(("Whoops! You took to long ({:0.1f} seconds) to make your move. You have lost your turn.".format(newTime)),playerNumber)
        return False
    else:
        pass
    
    (isHit,isSunk,shipName) = opponent.shotAt(r, c)   # determines if the ship has been hit or sunk
    if isHit:
        player.markTargetHit(r, c)                # Marks if you have sunk or hit your opponents ship
        if isSunk:
            d.message(("You have sunk {}'s {}!").format(opponent.getName(),shipName),playerNumber) 
            d.newLine()
        else:
            d.message(("You hit {}'s {}!").format(opponent.getName(),shipName),playerNumber)
            d.newLine()

    else:
        player.markTargetMiss(r,c)
        d.message(("Miss!!"),playerNumber)   # Marks if you missed your opponents ship
        d.newLine()        

    if opponent.allShipsSunk():
        d.displayUnits(p1,p2)
        return True
    else:                        # Determines if the game is over
        return False



def random_turn(d: Display, p1: BattleshipPlayer, p2: BattleshipPlayer, playerNumber: int):
    d.displayUnits(p1,p2)
    player = p2
    opponent = p1
    legalLoc = False
    while legalLoc == False:
        r = random.randint(0, 9)                                    # Getting random locations
        c = random.randint(0, 9)
        gShot = chr(r + ord('a')) + str(c + 1)                      # Converts string to location
        legalLoc = legalPlacement(gShot)                                       
    d.message(("{} shot at {}".format(player.getName(), gShot)),playerNumber)                 
    (r,c) = gridToLoc(gShot)
    (isHit,isSunk,shipName) = opponent.shotAt(r,c)

    if not player.target.isEmpty(r,c):
        d.message("Incorrect grid location, you have already shot there")
       
    elif isHit:
        player.markTargetHit(r, c)
        d.message(("The Computer hit your {}!".format(shipName)),playerNumber)      # Same code here as in original turn, a bunch of statements
        d.newLine()
        if isSunk:
            d.message(("The Computer has sunk your {}".format(shipName)),playerNumber)
            d.newLine()
    else:
        player.markTargetMiss(r,c)
        d.message(("Miss!!"),playerNumber)
        d.newLine()
       
    if opponent.allShipsSunk():
        return True
    else:
        return False



def playBattleship(d: Display, settings: Setting) -> None:
       # ask for each player names
    d.clearScreen()
    (ships_list, len_sl) = get_ships_list()   

    playSpeedgame = False                                                 # Init that you aren't playing extra features
    playRandomgame = False           
    speed_game = input("Would you like to play speed mode? ")                                                                
    if speed_game.strip().lower() == "yes":
        print("Here are the rules of the game:")                          # If you play, states rule and sets playing the game to True
        print("   1. The normal rules of BattleShip still apply.")
        print("   2. However, you only have 10 seconds to make your move. Otherwise you lose your turn.")
        print("   3. Have Fun and play fast!")
        p1Name = input("What is your name player 1? ")
        p2Name = input("What is your name player 2? ")    
        p1 = BattleshipPlayer(p1Name)                                    # Initializing boards
        p2 = BattleshipPlayer(p2Name) 
        playSpeedgame = True  
    else:
        random_input = input("Do you want to play against a bot? ")      # Asks if you want to play against bot and initializing p2 to "The Computer"    
        if random_input.strip().lower() == "yes": 
            p1Name = input("What is your name player 1? ")            
            p1 = BattleshipPlayer(p1Name)        
            p2 = BattleshipPlayer("The Computer")
            playRandomgame = True
        else:
            p1Name = input("What is your name player 1? ")               # Baseline game
            p2Name = input("What is your name player 2? ")                # Initializes the boards
            p1 = BattleshipPlayer(p1Name)
            p2 = BattleshipPlayer(p2Name)
          
    playAgain = ''
    while playAgain != 'no':                                            # Keep on playing until they say no
        d.clearScreen()
        if playSpeedgame:                                              # each player places their 5 ships
            initPlayer(d, p1)
            initPlayer(d, p2)
        elif playRandomgame:
            initPlayer(d,p1)
            Init_Random(d,p2)      
        else:
            initPlayer(d, p1)
            initPlayer(d, p2)

        # take turns between player 1 and 2 until one player sinks the other's ships

        playerNumber = 1
        p1_allsunk = False
        p2_allsunk = False
        while (p1_allsunk == False) and (p2_allsunk == False):
            if playerNumber == 1:
                p2_allsunk = turn(d,p1,p2,playerNumber,playSpeedgame)  #Speed mode and normal are intergrated into one function
                playerNumber = 2
            else:                                                # If all ships aren't sunk keep taking turns
                if playRandomgame:
                    p1_allsunk = random_turn(d,p1,p2,playerNumber)
                    playerNumber = 1
                else:                                                    # random and normal are seperated
                    p1_allsunk = turn(d,p1,p2,playerNumber,playSpeedgame)
                    playerNumber = 1

        if p1_allsunk:                                                                 # Sends message for who won the game 
            print("Congratulations {}! You have sunk all {} of {}'s ships.".format( p2.getName(), len_sl, p1.getName()))
        else: 
            print("Congratulations {}! You have sunk all {} of {}'s ships.".format( p1.getName(), len_sl, p2.getName()))
        print("Game Over!")
            
        # update the score
        if p1.allShipsSunk():
            p2.updateScore(1)
        else:                  
            p1.updateScore(1)

        # check if they want to play again
        playAgain = input("Would you like to play again? ")
        playAgain = playAgain.lower()
        if playAgain == "yes":
            p1.resetUnit()
            p2.resetUnit()
            continue

        if p1.getScore() == 0:
            print("{} did not win. ".format(p1.getName()), end='')
        elif p1.getScore() == 1:
            print("{} won once. ".format(p1.getName()), end='')
        else:
            print("{} won {} times. ".format(p1.getName(),p1.getScore()), end='')       # The score of the games they played
        
        if p2.getScore() == 0:
            print("{} did not win.".format(p2.getName()))                       
        elif p2.getScore() == 1:
            print("{} won once.".format(p2.getName()))
        else:
            print("{} won {} times.".format(p2.getName(), p2.getScore()))
        print("Hope you enjoyed playing BATTLESHIP!!!")



def main():
    d = Display()
    # d.message(Letter('X', 'red'))  # example of writing a red X  (you can remove this...)
    d.message("Let's play Battleship!")

    settings = Setting()
    settings.setSetting('mode', 'basic')
    settings.setSetting('numplayers', 2)

    playBattleship(d, settings)

if __name__ == "__main__":
    main()