class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}

        def dfs(i,total):
            if i >= len(nums):
                return 0
            if (i,total) in memo:
                return memo[(i,total)]
            
            # take 
            a = nums[i] + dfs(i+2, total)
            # skip
            b = dfs(i+1, total)
            memo[(i,total)] = max(a,b)
            return memo[(i,total)]
        return dfs(0,0)
        