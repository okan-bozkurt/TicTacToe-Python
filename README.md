# Tic Tac Toe Python Project

This repository contains two different implementations of the classic Tic Tac Toe game in Python:
1. **Procedural Implementation** (`Tic Tac Toe.py`): A simple, function-based approach.
2. **Object-Oriented Implementation** (`Tic Tac Toe OOP.py`): A structured approach using classes and NumPy.

## Features

- **2-Player Mode:** Play against another human on the same computer.
- **Input Validation:** Prevents invalid moves and out-of-bounds inputs.
- **Win Detection:** Automatically detects rows, columns, and diagonal wins.
- **Draw Detection:** Announces a tie when the board is full.

## Requirements

- Python 3.x
- NumPy (for the OOP version)

```bash
pip install numpy
```

## files

- `Tic Tac Toe.py`: Procedural version using lists.
- `Tic Tac Toe OOP.py`: Object-Oriented version using NumPy arrays.
- `main.py`: Entry point (currently empty).

## Usage

To play the OOP version:
```bash
python "Tic Tac Toe OOP.py"
```

To play the procedural version:
```bash
python "Tic Tac Toe.py"
```

## How to Play

1. The game is played on a 3x3 grid.
2. Player 1 is **X** and Player 2 is **O**.
3. Players take turns entering the row and column numbers (0-2) to place their mark.
4. The first player to get 3 of their marks in a row (up, down, across, or diagonally) is the winner.
