class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        res = 0
        def dfs(r,c):
            nonlocal res
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return 0
            if grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0
            
            res = dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1) + 1
            return res

        for r in range(ROWS):
            for c in range(COLS):
                res = max(res, dfs(r,c))
        return res