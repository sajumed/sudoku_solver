"""
Sudoku Solver using Backtracking Algorithm
Main solver class and logic
"""

class SudokuSolver:
    def __init__(self, board):
        """
        Initialize solver with a Sudoku board
        Board should be a 9x9 2D list, use 0 for empty cells
        """
        self.board = board
        self.size = 9
        self.subgrid_size = 3
    
    def print_board(self):
        """Print the Sudoku board in a readable format"""
        for i in range(self.size):
            if i % 3 == 0 and i != 0:
                print("-" * 21)
            
            for j in range(self.size):
                if j % 3 == 0 and j != 0:
                    print("| ", end="")
                
                if j == 8:
                    print(self.board[i][j] if self.board[i][j] != 0 else ".")
                else:
                    print(f"{self.board[i][j] if self.board[i][j] != 0 else '.'} ", end="")
    
    def find_empty(self):
        """Find the next empty cell (represented by 0)"""
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:
                    return (i, j)  # row, col
        return None
    
    def is_valid(self, num, pos):
        """Check if placing num at position pos is valid"""
        row, col = pos
        
        # Check row
        for j in range(self.size):
            if self.board[row][j] == num and j != col:
                return False
        
        # Check column
        for i in range(self.size):
            if self.board[i][col] == num and i != row:
                return False
        
        # Check 3x3 subgrid
        subgrid_x = col // self.subgrid_size
        subgrid_y = row // self.subgrid_size
        
        for i in range(subgrid_y * self.subgrid_size, (subgrid_y + 1) * self.subgrid_size):
            for j in range(subgrid_x * self.subgrid_size, (subgrid_x + 1) * self.subgrid_size):
                if self.board[i][j] == num and (i, j) != pos:
                    return False
        
        return True
    
    def solve(self):
        """Solve the Sudoku using backtracking algorithm"""
        empty = self.find_empty()
        
        # If no empty cells, puzzle is solved
        if not empty:
            return True
        
        row, col = empty
        
        for num in range(1, 10):
            if self.is_valid(num, (row, col)):
                # Try placing the number
                self.board[row][col] = num
                
                # Recursively try to solve the rest
                if self.solve():
                    return True
                
                # If placing num doesn't lead to solution, backtrack
                self.board[row][col] = 0
        
        # No number works, trigger backtracking
        return False
    
    def get_solution(self):
        """Return the solved board"""
        return self.board