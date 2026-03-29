maze = [
    [0, 1, 0],
    [0, 0, 0],
    [1, 0, 0]
]

start = (0, 0)
end = (2, 2)

from collections import deque

def bfs(maze, start, end):
    rows = len(maze)
    cols = len(maze[0])

    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        (r, c), path = queue.popleft()

        if (r, c) == end:
            return path
        
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nr = r + dr
            nc = c + dc 

            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr][nc] == 0 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append(((nr, nc), path + [(nr, nc)]))

    return None 

path = bfs(maze, start, end)

if path:
    print("Shortest path:", path)

else:
    print("No path found")    

                 
