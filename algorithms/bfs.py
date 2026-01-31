from collections import deque

def bfs_steps(maze, start, goal):
    queue = deque([start])
    visited = {start}
    parent = {}
    frontier = {start}

    while queue:
        current = queue.popleft()
        frontier.discard(current)

        yield current, visited, frontier, None

        if current == goal:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            yield current, visited, frontier, path
            return

        r, c = current
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r + dr, c + dc
            if maze[nr][nc] == 0 and (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = current
                queue.append((nr, nc))
                frontier.add((nr, nc))
