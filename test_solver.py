"""
Test script for the Sudoku solver
"""
from sudoku_solver import solve_sudoku, print_board, is_valid
from sudoku_examples import EASY_SUDOKU, HARD_SUDOKU
import copy

def test_solver():
    """Test the solver with example puzzles"""
    
    print("Testing Sudoku Solver...")
    
    # Test easy puzzle
    print("\n1. Testing Easy Puzzle:")
    easy_board = copy.deepcopy(EASY_SUDOKU)
    print_board(easy_board)
    
    if solve_sudoku(easy_board):
        print("\nEasy puzzle solved successfully!")
        print_board(easy_board)
    else:
        print("Failed to solve easy puzzle!")
    
    # Test hard puzzle
    print("\n2. Testing Hard Puzzle:")
    hard_board = copy.deepcopy(HARD_SUDOKU)
    print_board(hard_board)
    
    if solve_sudoku(hard_board):
        print("\nHard puzzle solved successfully!")
        print_board(hard_board)
    else:
        print("Failed to solve hard puzzle!")
    
    # Test validation function
    print("\n3. Testing Validation Function:")
    test_board = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8]
    ]
    
    # Test valid placement
    print(f"Valid placement of 1 at (0,0): {is_valid(test_board, 0, 0, 1)}")  # Should be False
    print(f"Valid placement of 9 at (0,2): {is_valid(test_board, 0, 2, 9)}")  # Should be False

if __name__ == "__main__":
    test_solver()