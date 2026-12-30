# Noughts and Crosses (Tic-Tac-Toe)

A simple two-player game built with Python and Kivy.

## Features

- 3×3 board, players X and O take turns
- Win and draw detection
- Score of X and O wins, kept while the app is open
- Restart button to start a new round (the score is kept)

## Requirements

- Python 3.8–3.14
- Kivy

## Installation (macOS, Homebrew Python)

```bash
cd tictactoe
python3 -m venv .venv
source .venv/bin/activate
python -m pip install kivy
```

## Running

```bash
source .venv/bin/activate
python main.py
```

## How to Play

1. X moves first.
2. Click an empty cell to place your mark.
3. The first player to get three marks in a row, column or diagonal wins.
4. Click Restart to start a new round.
5. Click New Game to reset the score.

## Code Structure (main.py)

| Element | Purpose |
|---|---|
| `WIN_LINES` | winning cell combinations |
| `COLOURS` | colours for X and O |
| `build()` | creates the interface |
| `make_move()` | handles a move and updates the score |
| `check_winner()` | checks for a win |
| `new_game()` | clears the board |

## Future Ideas

- Highlight the winning line
- Play against the computer
- Online mode
