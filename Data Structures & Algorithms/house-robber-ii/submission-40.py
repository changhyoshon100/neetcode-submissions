class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        memo = {}
        def dfs(i, nums):
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            
            memo[i] = max(dfs(i+1, nums), dfs(i+2, nums) + nums[i])
            return memo[i]
        
        arr1 = nums[1:]
        arr2 = nums[:-1]

        a = dfs(0, arr1)
        memo = {}
        b = dfs(0, arr2)
        return max(a,b)