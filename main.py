import pygame

from algorithms.bfs import bfs_steps
from algorithms.dfs import dfs_steps
from maze.generator import generate_large_maze
from visualizer.pygame_view import draw_maze, CELL_SIZE

def make_generator(algo_name: str):
    if algo_name == "BFS":
        return bfs_steps(MAZE, START, GOAL)
    return dfs_steps(MAZE, START, GOAL)

def main():
    global MAZE, START, GOAL
    
    MAZE, START, GOAL = generate_large_maze()
    pygame.init()

    width = len(MAZE[0]) * CELL_SIZE
    height = len(MAZE) * CELL_SIZE
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Maze Search Visualizer (BFS / DFS)")

    clock = pygame.time.Clock()

    algo = "BFS"
    gen = make_generator(algo)

    paused = False
    steps_per_second = 60  # adjust with up/down

    current = None
    visited = set()
    frontier = set()
    final_path = None  # None while running; [] if no path; [..] if found

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                elif event.key == pygame.K_SPACE:
                    paused = not paused

                elif event.key == pygame.K_r:
                    gen = make_generator(algo)
                    current, visited, frontier, final_path = None, set(), set(), None

                elif event.key == pygame.K_b:
                    algo = "BFS"
                    gen = make_generator(algo)
                    current, visited, frontier, final_path = None, set(), set(), None

                elif event.key == pygame.K_d:
                    algo = "DFS"
                    gen = make_generator(algo)
                    current, visited, frontier, final_path = None, set(), set(), None

                elif event.key == pygame.K_UP:
                    steps_per_second = min(600, steps_per_second + 20)
                elif event.key == pygame.K_DOWN:
                    steps_per_second = max(1, steps_per_second - 20)

        # Advance algorithm
        if not paused and final_path is None:
            # do several steps per frame depending on speed
            steps_this_frame = max(1, steps_per_second // 60)
            for _ in range(steps_this_frame):
                try:
                    current, visited, frontier, maybe_done = next(gen)
                    if maybe_done is not None:
                        final_path = maybe_done
                        break
                except StopIteration:
                    final_path = []
                    break

        # Draw
        draw_maze(screen, MAZE, current, visited, frontier, final_path, START, GOAL)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
