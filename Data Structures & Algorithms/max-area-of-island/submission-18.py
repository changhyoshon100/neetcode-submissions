class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        memo = {}
        ROWS, COLS = len(grid), len(grid[0])
        total = 0
        def dfs(r,c):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return 0
            if grid[r][c] != 1:
                return 0
            if (r,c) in memo:
                return memo[(r,c)]
            grid[r][c] = 0
            res = (
                dfs(r+1,c) +
                dfs(r-1,c) +
                dfs(r,c+1) +
                dfs(r,c-1)
            ) + 1
            memo[(r,c)] = res
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    total = max(total, dfs(r,c))
        return total
            
        
