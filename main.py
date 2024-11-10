"""
Main script to run the Sudoku solver
"""
from sudoku_solver import solve_sudoku, print_board
from sudoku_examples import get_example_puzzle
import time

def main():
    print("=== Sudoku Solver ===")
    print("1. Solve easy example")
    print("2. Solve hard example")
    print("3. Solve custom puzzle")
    
    choice = input("\nChoose an option (1-3): ").strip()
    
    if choice == "1":
        board = get_example_puzzle("easy")
        print("\nEasy Sudoku Puzzle:")
        print_board(board)
        
    elif choice == "2":
        board = get_example_puzzle("hard")
        print("\nHard Sudoku Puzzle:")
        print_board(board)
        
    elif choice == "3":
        board = get_example_puzzle("empty")
        print("\nEnter your Sudoku puzzle (use 0 for empty cells):")
        for i in range(9):
            row_input = input(f"Row {i+1} (9 numbers separated by spaces): ").split()
            if len(row_input) != 9:
                print("Error: Please enter exactly 9 numbers")
                return
            board[i] = [int(num) for num in row_input]
        
        print("\nYour Sudoku Puzzle:")
        print_board(board)
    
    else:
        print("Invalid choice!")
        return
    
    # Solve the puzzle
    print("\nSolving...")
    start_time = time.time()
    
    if solve_sudoku(board):
        end_time = time.time()
        print(f"\nSolved in {end_time - start_time:.4f} seconds!")
        print("\nSolution:")
        print_board(board)
    else:
        print("\nNo solution exists for this Sudoku puzzle!")

if __name__ == "__main__":
    main()