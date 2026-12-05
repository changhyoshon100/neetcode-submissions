class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()
        ROWS, COLS = len(grid), len(grid[0])
        INF = 2147483647
        visit = set()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r,c,0))
                    
        directions = [(-1,0),(1,0),(0,1),(0,-1)]
        
        while queue:
            for i in range(len(queue)):
                r,c,dist = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
                        continue
                    if grid[nr][nc] != INF:
                        continue

                    grid[nr][nc] = dist + 1
                    queue.append((nr,nc, dist + 1))
            

