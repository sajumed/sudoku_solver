# Sudoku Solver using Backtracking Algorithm

A Python implementation of a Sudoku solver using the backtracking algorithm.

## Files Overview

- `sudoku_solver.py` - Main solver class with backtracking logic
- `sudoku_utils.py` - Utility functions for board operations
- `examples.py` - Example puzzles and demonstration code
- `main.py` - Interactive command-line interface

## How to Use

### Quick Start

1. Run the main program:
```bash
python main.py
```

2. Follow the interactive menu to:
   - Solve example puzzles
   - Enter puzzles as strings
   - Input puzzles manually

### Using the Solver Programmatically

```python
from sudoku_solver import SudokuSolver

# Create a puzzle (0 represents empty cells)
puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Create solver and solve
solver = SudokuSolver(puzzle)
if solver.solve():
    print("Solved!")
    solver.print_board()
else:
    print("No solution found")
```

### String Input Format

You can also input puzzles as strings (81 characters):
- Use numbers 1-9 for given cells
- Use 0 or . for empty cells
- Example: `"530070000600195000098000060800060003400803001700020006060000280000419005000080079"`

```python
from sudoku_utils import create_board_from_string

puzzle_string = "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
board = create_board_from_string(puzzle_string)
solver = SudokuSolver(board)
solver.solve()
```

## Features

- **Backtracking Algorithm**: Efficiently solves Sudoku puzzles
- **Input Flexibility**: Accepts puzzles as 2D arrays or strings
- **Validation**: Checks if solutions are valid
- **Interactive Interface**: Easy-to-use command-line interface
- **Performance Tracking**: Measures solving time

## Algorithm Explanation

The backtracking algorithm works by:
1. Finding the next empty cell
2. Trying numbers 1-9 in that cell
3. Checking if the number is valid (no conflicts in row, column, or 3x3 box)
4. If valid, recursively solving the rest of the puzzle
5. If no number works, backtracking to the previous cell

## Requirements

- Python 3.6 or higher
- No external dependencies

## Running the Examples

```bash
python examples.py
```

This will demonstrate solving both easy and hard puzzles with validation.