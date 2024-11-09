"""
Custom Sudoku solver for user input
"""

from sudoku_solver import solve_sudoku, print_board

def input_sudoku():
    """
    Allow user to input their own Sudoku puzzle
    """
    print("Enter your Sudoku puzzle (use 0 for empty cells):")
    print("Enter each row as 9 numbers separated by spaces")
    print("Example: 5 3 0 0 7 0 0 0 0")
    
    board = []
    for i in range(9):
        while True:
            try:
                row_input = input(f"Row {i+1}: ").strip()
                if not row_input:
                    print("Please enter 9 numbers separated by spaces")
                    continue
                
                row = [int(x) for x in row_input.split()]
                if len(row) != 9:
                    print("Please enter exactly 9 numbers")
                    continue
                
                if any(x < 0 or x > 9 for x in row):
                    print("Numbers must be between 0 and 9")
                    continue
                
                board.append(row)
                break
            except ValueError:
                print("Please enter valid numbers only")
    
    return board

def solve_custom():
    """
    Solve a custom Sudoku puzzle from user input
    """
    board = input_sudoku()
    
    print("\nYour puzzle:")
    print_board(board)
    
    confirm = input("\nSolve this puzzle? (y/n): ").lower().strip()
    if confirm == 'y':
        if solve_sudoku(board):
            print("\nSolved puzzle:")
            print_board(board)
        else:
            print("\nNo solution exists for this puzzle!")
    else:
        print("Solving cancelled.")

if __name__ == "__main__":
    solve_custom()