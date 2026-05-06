# Battleship Game

A terminal-based Python implementation of the classic **Battleship** game.  
Players place ships on a 10x10 ocean board, take turns firing at grid locations, and try to sink all of the opponent's ships.

This project includes support for:

- Two-player Battleship
- Speed mode with a 10-second move timer
- Player vs. computer mode
- Colored terminal output for ships, hits, and misses
- Separate ocean and target boards for each player

## Project Structure

| File | Purpose |
|---|---|
| `game.py` | Main version of the game. Handles player setup, ship placement, turns, speed mode, bot mode, scoring, and replay logic. |
| `gameRG.py` | Alternate/earlier version of the game logic with a separate random bot turn function. |
| `battleshipplayer.py` | Defines the `BattleshipPlayer` class, including the player's ocean board, target board, score, ship placement, shots, and reset logic. |
| `board.py` | Defines a generic 2D board used by both ocean and target boards. |
| `oceanboard.py` | Defines the board where a player's ships are placed and tracks hits on those ships. |
| `targetboard.py` | Defines the board where a player tracks shots fired at the opponent. |
| `ship.py` | Defines the `Ship` class, including ship type, size, location, orientation, hit status, and sunk status. |
| `display.py` | Handles terminal display, board printing, cursor movement, and player prompts. |
| `letter.py` | Defines colored letters using ANSI escape codes for terminal output. |
| `setting.py` | Stores simple game settings in a dictionary. |

## Requirements

This project uses only Python's standard library.

You need:

- Python 3.x
- A terminal that supports ANSI escape codes for colored output

No external packages are required.

## How to Run

From the project folder, run:

```bash
python game.py
