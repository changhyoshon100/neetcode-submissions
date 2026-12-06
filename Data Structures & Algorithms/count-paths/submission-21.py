class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        def dfs(i,j):
            if i == 0 and j == 0:
                return 1
            if i > m or i < 0 or j > n or j < 0:
                return 0
            if (i,j) in memo:
                return memo[(i,j)]
            
            memo[(i,j)] = dfs(i-1,j) + dfs(i,j-1)
            return memo[(i,j)]
            
        return dfs(m-1,n-1)
        