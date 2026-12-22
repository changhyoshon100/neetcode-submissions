class Solution:
    def shortestDistance(self, maze: List[List[int]], start: List[int], destination: List[int]) -> int:
        ROWS, COLS = len(maze), len(maze[0])
        distance = [[float('inf')] * COLS for _ in range(ROWS)]

        x, y = start
        queue = deque([(x, y)])
        dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        distance[x][y] = 0
        

        while queue:
            r, c = queue.popleft()

            for dr, dc in dirs:
                step = 0
                nr, nc = r + dr, c + dc
                while (0 <= nr < ROWS) and (0 <= nc < COLS) and maze[nr][nc] == 0:
                    nr += dr
                    nc += dc
                    step += 1
                nr -= dr
                nc -= dc
                
                if distance[r][c] + step < distance[nr][nc]:
                    distance[nr][nc] = distance[r][c] + step
                    queue.append((nr,nc))
        x,y = destination
        return distance[x][y] if distance[x][y] != float('inf') else -1
                
        