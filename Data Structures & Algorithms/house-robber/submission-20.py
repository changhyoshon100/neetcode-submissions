class Solution:
    def rob(self, nums: List[int]) -> int:
         # 1,2,3 is money
        # 1,2 can not be robbed
        # max? 
        # 1 + 3 => ans = 4
        memo = {}
        def dfs(i):
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            
            memo[i] = max(dfs(i+1), dfs(i + 2) + nums[i])
            return memo[i]

        return max(dfs(0), dfs(1))
        # nums = [1,2,3]
        # dfs(0) => max(1 + 3, 3) = 4
        # dfs(1) => max(2 + 0, 3) = 3
        # dfs(2) => max(3) = 3

        