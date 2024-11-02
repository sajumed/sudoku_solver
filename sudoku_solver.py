"""
Sudoku Solver using Backtracking Algorithm
Main solver implementation
"""

def is_valid(board, row, col, num):
    """
    Check if placing 'num' at position (row, col) is valid
    """
    # Check row
    for i in range(9):
        if board[row][i] == num:
            return False
    
    # Check column
    for i in range(9):
        if board[i][col] == num:
            return False
    
    # Check 3x3 box
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    
    return True

def find_empty_cell(board):
    """
    Find the next empty cell (represented by 0)
    Returns (row, col) tuple or None if no empty cells
    """
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def solve_sudoku(board):
    """
    Solve Sudoku using backtracking algorithm
    Returns True if solved, False if no solution exists
    """
    empty_cell = find_empty_cell(board)
    
    # If no empty cells, puzzle is solved
    if not empty_cell:
        return True
    
    row, col = empty_cell
    
    # Try numbers 1-9
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            # Place the number
            board[row][col] = num
            
            # Recursively try to solve the rest
            if solve_sudoku(board):
                return True
            
            # If not successful, backtrack
            board[row][col] = 0
    
    # No solution found
    return False

def print_board(board):
    """
    Print the Sudoku board in a readable format
    """
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            
            if board[i][j] == 0:
                print(".", end=" ")
            else:
                print(board[i][j], end=" ")
        print()