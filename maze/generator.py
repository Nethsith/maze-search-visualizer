import random
from typing import List, Tuple

def generate_maze(width: int, height: int, seed: int = None) -> Tuple[List[List[int]], Tuple[int, int], Tuple[int, int]]:
    """
    Generate a maze using recursive backtracking algorithm.
    
    Returns:
        - maze: 2D list where 1 = wall, 0 = path
        - start: (row, col) tuple for starting position
        - goal: (row, col) tuple for goal position
    """
    if seed is not None:
        random.seed(seed)
    
    # Ensure odd dimensions for proper maze structure
    if width % 2 == 0:
        width += 1
    if height % 2 == 0:
        height += 1
    
    # Initialize maze with all walls
    maze = [[1 for _ in range(width)] for _ in range(height)]
    
    # Recursive backtracking
    def carve(row: int, col: int):
        maze[row][col] = 0  # Mark as path
        
        # Directions: up, right, down, left (2 cells away)
        directions = [(row - 2, col), (row, col + 2), (row + 2, col), (row, col - 2)]
        random.shuffle(directions)
        
        for next_row, next_col in directions:
            # Check bounds
            if 0 <= next_row < height and 0 <= next_col < width:
                # If next cell is a wall (unvisited)
                if maze[next_row][next_col] == 1:
                    # Carve wall between current and next
                    wall_row = (row + next_row) // 2
                    wall_col = (col + next_col) // 2
                    maze[wall_row][wall_col] = 0
                    
                    # Recursively carve from next cell
                    carve(next_row, next_col)
    
    # Start carving from (1, 1) which is the first odd position
    carve(1, 1)
    
    # Set start and goal positions (ensure they're on valid paths)
    start = (1, 1)
    goal = (height - 2, width - 2)
    
    return maze, start, goal


def generate_large_maze(seed: int = None) -> Tuple[List[List[int]], Tuple[int, int], Tuple[int, int]]:
    """Generate a large maze similar to the image provided."""
    return generate_maze(41, 31, seed)
