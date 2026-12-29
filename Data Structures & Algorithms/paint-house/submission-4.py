class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        memo = {}
        def dfs(i, prevColor):
            if i == len(costs):
                return 0
            if (i,prevColor) in memo:
                return memo[(i,prevColor)]
            res = float('inf')
            for j in range(3):
                if j == prevColor:
                    continue
                
                res = min(res, costs[i][j] + dfs(i+1, j))
                memo[(i,prevColor)] = res
            return res
                


        return dfs(0,-1)