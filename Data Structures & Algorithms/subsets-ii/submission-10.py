class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        def dfs(subsets, i):
            if i == len(nums):
                cp = subsets.copy()
                res.append(cp)
                return

            subsets.append(nums[i])
            dfs(subsets, i+1)
            while i + 1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            subsets.pop()
            dfs(subsets, i+1)
            
        dfs([], 0)

        return res
        