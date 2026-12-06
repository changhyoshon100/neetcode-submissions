class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}

        def dfs(i):
            if i >= len(cost):
                return 0
            if i in memo:
                return memo[i]
            
            memo[i] = min(dfs(i+1), dfs(i+2)) + cost[i]
            return memo[i]

        return min(dfs(0), dfs(1))
        # cost = [1,3,2,4]
        # dfs(0) => min(dfs(1), dfs(2)) + cost[0] = min(dfs(1), dfs(2)) + 1 => 1
        # dfs(1) => min(dfs(2), dfs(3)) + cost[1] = min(dfs(2), dfs(3)) + 3 => 3
        # dfs(2) => min(dfs(3), dfs(4)) + cost[2] => 3
        # dfs(3) => cost[3] = 5
        # dfs(4) = 0 => 