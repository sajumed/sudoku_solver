# Sudoku Solver using Backtracking Algorithm

A Python implementation of a Sudoku solver using the backtracking algorithm.

## Files Structure

- `sudoku_solver.py` - Core solver functions
- `sudoku_examples.py` - Example Sudoku puzzles
- `main.py` - Main executable script
- `test_solver.py` - Test script for verification

## How to Use

### Option 1: Run the main program
```bash
python main.py
```

This will present you with a menu:
1. **Solve easy example** - Solves a pre-defined easy Sudoku puzzle
2. **Solve hard example** - Solves a pre-defined hard Sudoku puzzle  
3. **Solve custom puzzle** - Allows you to input your own Sudoku puzzle

### Option 2: Use the solver in your code
```python
from sudoku_solver import solve_sudoku, print_board
from sudoku_examples import get_example_puzzle

# Get a puzzle
board = get_example_puzzle("easy")

# Print original puzzle
print("Original:")
print_board(board)

# Solve the puzzle
if solve_sudoku(board):
    print("Solved:")
    print_board(board)
else:
    print("No solution found!")
```

### Option 3: Test the solver
```bash
python test_solver.py
```

## Input Format

When entering custom puzzles, use `0` to represent empty cells. For example:
```
Row 1: 5 3 0 0 7 0 0 0 0
Row 2: 6 0 0 1 9 5 0 0 0
...
```

## Algorithm

The solver uses a **backtracking algorithm** that:
1. Finds the next empty cell
2. Tries numbers 1-9 in that cell
3. Checks if the placement is valid
4. Recursively continues with the next cell
5. Backtracks if no valid number is found

## Features

- Solves any valid 9x9 Sudoku puzzle
- Handles easy to extremely hard puzzles
- Provides timing information
- Clean, readable board display
- Comprehensive testing

## Requirements

- Python 3.6 or higher
- No external dependencies

The solver is efficient and can handle most Sudoku puzzles quickly, though extremely hard puzzles might take a bit longer due to the nature of the backtracking algorithm.