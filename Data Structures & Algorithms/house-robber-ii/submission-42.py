class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        res = 0
        
        def dfs(i, total, arr):
            if i >= len(arr):
                return 0
            
            if (i, total) in memo:
                return memo[(i, total)]
            

            memo[(i,total)] = max(dfs(i+2, total, arr) + arr[i], dfs(i+1, total, arr))

            return memo[(i, total)]

        arr1 = nums[1:]
        arr2 = nums[:-1]
        memo = {}
        res = max(res, dfs(0, 0, arr1))
        memo = {}
        res = max(res, dfs(0, 0, arr2))
        return res
        