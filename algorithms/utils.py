from typing import Iterable, Tuple, List

Pos = Tuple[int, int]
Grid = List[List[int]]

def neighbors_4(maze: Grid, r: int, c: int) -> Iterable[Pos]:
    """4-direction neighbors that are inside bounds and on path (0)."""
    h, w = len(maze), len(maze[0])
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < h and 0 <= nc < w and maze[nr][nc] == 0:
            yield (nr, nc)

def reconstruct_path(parent: dict, start: Pos, goal: Pos):
    if start == goal:
        return [start]
    if goal not in parent:
        return []
    cur = goal
    path = [cur]
    while cur != start:
        cur = parent[cur]
        path.append(cur)
    path.reverse()
    return path
