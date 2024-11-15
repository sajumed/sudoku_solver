# Sudoku Solver using Backtracking Algorithm

## Overview
This Python project implements a Sudoku solver using the backtracking algorithm. The solution is organized into multiple files for better maintainability and reusability.

## Files Description

1. **`sudoku_solver.py`** - Core solver implementation with backtracking algorithm
2. **`sudoku_examples.py`** - Predefined Sudoku puzzles for testing
3. **`main.py`** - Main application demonstrating the solver with examples
4. **`custom_solver.py`** - Interactive solver for user-input puzzles

## How to Use

### Quick Start
Run the main demonstration:
```bash
python main.py
```
This will solve predefined easy and hard Sudoku puzzles and display the results.

### Solve Custom Puzzles
1. Run the custom solver:
```bash
python custom_solver.py
```

2. Enter your Sudoku puzzle when prompted:
   - Use numbers 1-9 for given cells
   - Use 0 or any character for empty cells
   - Enter each row as 9 numbers separated by spaces

### Using in Your Code
```python
from sudoku_solver import solve_sudoku, print_board

# Create your Sudoku board (0 represents empty cells)
board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    # ... rest of the board
]

# Solve the puzzle
if solve_sudoku(board):
    print("Solution found:")
    print_board(board)
else:
    print("No solution exists")
```

## Algorithm Explanation

The solver uses a **backtracking algorithm**:
1. Find the next empty cell
2. Try numbers 1-9 in that cell
3. Check if the number is valid (no conflicts in row, column, or 3x3 box)
4. If valid, place the number and recursively solve the rest
5. If no number works, backtrack and try a different number

## Requirements
- Python 3.6 or higher
- No external dependencies required

## Features
- ✅ Solves any valid Sudoku puzzle
- ✅ Handles easy to extremely hard puzzles
- ✅ Clean, readable output format
- ✅ Interactive mode for custom puzzles
- ✅ Predefined examples for testing
- ✅ Fast execution using efficient backtracking

## Notes
- The solver assumes the input puzzle is valid (has at least one solution)
- For puzzles with multiple solutions, it will find one valid solution
- Empty boards will be filled with a valid Sudoku configuration