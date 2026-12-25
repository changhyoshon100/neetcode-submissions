class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        memo = {}
        def dfs(i, prevColor):
            if i == len(costs):
                return 0
            if (i, prevColor) in memo:
                return memo[(i, prevColor)]
            res = float('inf')
            for c in range(3):
                if c == prevColor:
                    continue
                res = min(res, costs[i][c] + dfs(i+1, c))
                memo[(i, prevColor)] = res
            return res


        return dfs(0,-1)