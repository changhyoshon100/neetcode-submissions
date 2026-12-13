class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subsets = []
        memo = {}

        def dfs(i, total):
            if total == target:
                cp = subsets.copy()
                res.append(cp)
                return 
            if total > target or i == len(nums):
                return 
            
            subsets.append(nums[i])
            dfs(i, total + nums[i])
            subsets.pop()
            dfs(i+1, total)
        dfs(0,0)
        return res