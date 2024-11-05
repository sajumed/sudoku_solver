"""
Main application to run the Sudoku solver
"""

from sudoku_solver import solve_sudoku, print_board
from sudoku_examples import get_example
import time

def solve_and_display(board, puzzle_name="Sudoku"):
    """
    Solve and display a Sudoku puzzle with timing
    """
    print(f"\n{'='*50}")
    print(f"SOLVING: {puzzle_name}")
    print(f"{'='*50}")
    
    print("\nOriginal Puzzle:")
    print_board(board)
    
    # Make a copy to preserve original
    board_copy = [row[:] for row in board]
    
    # Solve with timing
    start_time = time.time()
    solved = solve_sudoku(board_copy)
    end_time = time.time()
    
    if solved:
        print(f"\nSolved in {end_time - start_time:.4f} seconds:")
        print_board(board_copy)
    else:
        print("\nNo solution exists for this puzzle!")

def main():
    """
    Main function to demonstrate the Sudoku solver
    """
    print("SUDOKU SOLVER USING BACKTRACKING ALGORITHM")
    print("=" * 50)
    
    # Solve easy puzzle
    easy_board = get_example('easy')
    solve_and_display(easy_board, "Easy Sudoku")
    
    # Solve hard puzzle
    hard_board = get_example('hard')
    solve_and_display(hard_board, "Hard Sudoku")
    
    # Demonstrate with empty board (will find a valid solution)
    empty_board = get_example('empty')
    solve_and_display(empty_board, "Empty Board (Random Solution)")

if __name__ == "__main__":
    main()