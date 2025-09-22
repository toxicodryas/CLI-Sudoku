# CLI-Sudoku
Simple CLI implementation of Sudoku written in Python
A fully interactive command-line Sudoku game written in Python. Generates puzzles of varying difficulty, validates user moves, and offers hints powered by a backtracking solver.

## Features
- **Random Puzzle Generation**: Create Easy, Medium, or Hard boards with unique solutions.
- **Interactive Gameplay**: Enter moves using chess-like coordinates (e.g. `A1 5`).
- **Hints & Validation**: Get a suggested move or receive immediate feedback on invalid inputs.
- **Clear & Replay**: Remove entries (`clear A1`) or start a new puzzle without restarting the script.

## Requirements
- Python 3.7+

No external dependencies—only the standard library (`random`).

## Usage
Clone this repository and run:

```bash
Python3 Sudoku.py