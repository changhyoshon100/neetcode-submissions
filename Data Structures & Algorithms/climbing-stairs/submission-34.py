class Solution:
    def climbStairs(self, n: int) -> int:
        
        memo = {}
        def dfs(step): # 5
            if step == 0:
                return 0
            if step == 1:
                return 1
            if step == 2:
                return 2
            if step == 3:
                return 3
            if step in memo:
                return memo[step]
            
            memo[step] = dfs(step - 1) + dfs(step - 2) # 4 3
            return memo[step]

        return dfs(n)
        # step = 5 -> step 4 + step 3 = 5 + 3 = 8
        # step = 4 -> step 3 + step 2 = 3 + 2 = 5
        # step = 3 -> step 2 + step 1 = 3
        # step 5 => 8


        
        