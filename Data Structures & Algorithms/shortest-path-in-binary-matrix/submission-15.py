class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
            
        queue = deque()

        direction = [(-1,0),(1,0),(0,-1),(0,1),(1,1),(1,-1),(-1,1),(-1,-1)]

        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0] == 1:
            return -1
        queue.append((0,0))
        distance = 0
        grid[0][0] = 1
        if ROWS == 1 and COLS == 1:
            return 1
        while queue:
            distance += 1
            for i in range(len(queue)):
                r, c = queue.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return distance
                for dr, dc in direction:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
                        continue
                    if grid[nr][nc] == 1:
                        continue
                    grid[nr][nc] = 1
                    queue.append((nr, nc))

            
        return -1