class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        ROWS, COLS = len(isConnected), len(isConnected[0])
        visit = set()

        def dfs(i):
            visit.add(i)
            
            for j in range(COLS):
                if isConnected[i][j] == 1 and j not in visit:
                    dfs(j)
        
        ans = 0
        for r in range(ROWS):
            if r not in visit:
                dfs(r)
                ans += 1
        return ans

