"""
Utility functions for Sudoku operations
"""

def create_board_from_string(board_string):
    """
    Create a Sudoku board from a string representation
    Format: "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
    Use 0 for empty cells
    """
    if len(board_string) != 81:
        raise ValueError("Board string must have exactly 81 characters")
    
    board = []
    for i in range(9):
        row = []
        for j in range(9):
            char = board_string[i * 9 + j]
            row.append(int(char) if char != '.' and char != '0' else 0)
        board.append(row)
    
    return board

def create_board_from_grid(grid):
    """
    Create a Sudoku board from a 2D list
    """
    if len(grid) != 9 or any(len(row) != 9 for row in grid):
        raise ValueError("Grid must be 9x9")
    
    return grid

def board_to_string(board):
    """Convert board to string representation"""
    result = ""
    for row in board:
        for num in row:
            result += str(num) if num != 0 else "0"
    return result

def is_valid_solution(board):
    """Check if a solved Sudoku board is valid"""
    # Check rows
    for row in board:
        if sorted(row) != list(range(1, 10)):
            return False
    
    # Check columns
    for col in range(9):
        column = [board[row][col] for row in range(9)]
        if sorted(column) != list(range(1, 10)):
            return False
    
    # Check 3x3 subgrids
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            subgrid = []
            for x in range(3):
                for y in range(3):
                    subgrid.append(board[i + x][j + y])
            if sorted(subgrid) != list(range(1, 10)):
                return False
    
    return True