"""
Example Sudoku puzzles and usage demonstration
"""

from sudoku_solver import SudokuSolver
from sudoku_utils import create_board_from_string, is_valid_solution

# Example Sudoku puzzles
EASY_PUZZLE = [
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

HARD_PUZZLE_STRING = "850002400720000009004000000000107002305000900040000000000080070017000000000036040"

def solve_example_puzzle():
    """Demonstrate solving an example puzzle"""
    print("=== Solving Easy Puzzle ===")
    solver = SudokuSolver(EASY_PUZZLE)
    
    print("\nOriginal Board:")
    solver.print_board()
    
    print("\nSolving...")
    if solver.solve():
        print("\nSolved Board:")
        solver.print_board()
        
        # Verify solution
        if is_valid_solution(solver.get_solution()):
            print("\n✓ Solution is valid!")
        else:
            print("\n✗ Solution is invalid!")
    else:
        print("\nNo solution exists for this puzzle")

def solve_from_string():
    """Demonstrate solving from string representation"""
    print("\n=== Solving Hard Puzzle from String ===")
    
    try:
        board = create_board_from_string(HARD_PUZZLE_STRING)
        solver = SudokuSolver(board)
        
        print("\nOriginal Board:")
        solver.print_board()
        
        print("\nSolving...")
        if solver.solve():
            print("\nSolved Board:")
            solver.print_board()
            
            if is_valid_solution(solver.get_solution()):
                print("\n✓ Solution is valid!")
            else:
                print("\n✗ Solution is invalid!")
        else:
            print("\nNo solution exists for this puzzle")
            
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    solve_example_puzzle()
    solve_from_string()