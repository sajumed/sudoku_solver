"""
Main entry point for the Sudoku Solver
Run this file to use the solver
"""

from sudoku_solver import SudokuSolver
from sudoku_utils import create_board_from_string
import time

def main():
    print("🎯 Sudoku Solver using Backtracking Algorithm")
    print("=" * 50)
    
    while True:
        print("\nChoose an option:")
        print("1. Solve example puzzle")
        print("2. Enter puzzle as string (81 characters)")
        print("3. Enter puzzle manually")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            solve_example()
        elif choice == "2":
            solve_from_string_input()
        elif choice == "3":
            solve_manual_input()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

def solve_example():
    """Solve a built-in example puzzle"""
    example_string = "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
    
    try:
        board = create_board_from_string(example_string)
        solver = SudokuSolver(board)
        
        print("\nExample Puzzle:")
        solver.print_board()
        
        start_time = time.time()
        if solver.solve():
            end_time = time.time()
            
            print("\nSolved Puzzle:")
            solver.print_board()
            print(f"\nTime taken: {end_time - start_time:.4f} seconds")
        else:
            print("\nNo solution exists for this puzzle")
            
    except Exception as e:
        print(f"Error: {e}")

def solve_from_string_input():
    """Solve puzzle from user string input"""
    print("\nEnter the Sudoku puzzle as a string of 81 characters.")
    print("Use numbers 1-9 for given cells and 0 or . for empty cells.")
    print("Example: 530070000600195000098000060800060003400803001700020006060000280000419005000080079")
    
    puzzle_string = input("\nEnter puzzle string: ").strip()
    
    # Replace dots with zeros and remove any spaces
    puzzle_string = puzzle_string.replace('.', '0').replace(' ', '')
    
    try:
        board = create_board_from_string(puzzle_string)
        solver = SudokuSolver(board)
        
        print("\nInput Puzzle:")
        solver.print_board()
        
        start_time = time.time()
        if solver.solve():
            end_time = time.time()
            
            print("\nSolved Puzzle:")
            solver.print_board()
            print(f"\nTime taken: {end_time - start_time:.4f} seconds")
        else:
            print("\nNo solution exists for this puzzle")
            
    except Exception as e:
        print(f"Error: {e}")

def solve_manual_input():
    """Solve puzzle from manual row-by-row input"""
    print("\nEnter the Sudoku puzzle row by row.")
    print("Use numbers 1-9 for given cells and 0 for empty cells.")
    print("Separate numbers with spaces.")
    print("Example for first row: 5 3 0 0 7 0 0 0 0")
    
    board = []
    try:
        for i in range(9):
            while True:
                row_input = input(f"Enter row {i+1}: ").strip()
                numbers = row_input.split()
                
                if len(numbers) != 9:
                    print("Please enter exactly 9 numbers separated by spaces")
                    continue
                
                try:
                    row = [int(num) for num in numbers]
                    board.append(row)
                    break
                except ValueError:
                    print("Please enter only numbers 0-9")
        
        solver = SudokuSolver(board)
        
        print("\nInput Puzzle:")
        solver.print_board()
        
        start_time = time.time()
        if solver.solve():
            end_time = time.time()
            
            print("\nSolved Puzzle:")
            solver.print_board()
            print(f"\nTime taken: {end_time - start_time:.4f} seconds")
        else:
            print("\nNo solution exists for this puzzle")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()