import pygame

# Tune this for the "line-wall" look:
# smaller = more like your screenshot
CELL_SIZE = 12

WALL_COLOR = (20, 20, 20)
PATH_COLOR = (245, 245, 245)

VISITED_COLOR = (255, 215, 0)      # yellow
FRONTIER_COLOR = (70, 130, 180)    # blue
FINAL_PATH_COLOR = (186, 85, 211)  # purple
START_COLOR = (50, 205, 50)        # green
GOAL_COLOR = (220, 20, 60)         # red

def draw_maze(screen, maze, current, visited, frontier, final_path, start, goal):
    rows, cols = len(maze), len(maze[0])

    # Base: walls and corridors
    for r in range(rows):
        for c in range(cols):
            rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if maze[r][c] == 1:
                pygame.draw.rect(screen, WALL_COLOR, rect)
            else:
                pygame.draw.rect(screen, PATH_COLOR, rect)

    def paint(cells, color):
        for (r, c) in cells:
            if 0 <= r < rows and 0 <= c < cols and maze[r][c] == 0:
                rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, color, rect)

    paint(visited, VISITED_COLOR)
    paint(frontier, FRONTIER_COLOR)

    if final_path:
        paint(final_path, FINAL_PATH_COLOR)

    paint([start], START_COLOR)
    paint([goal], GOAL_COLOR)

    # current outline
    if current:
        r, c = current
        rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, (0, 0, 0), rect, 1)
