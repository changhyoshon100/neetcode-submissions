class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()
        def dfs(nums, i, total, res):
            if total == target:
                cp = res.copy()
                ans.append(cp)
                return 
            if i == len(nums) or total > target:
                return 
            res.append(nums[i])
            dfs(nums, i+1, total + nums[i], res)
            res.pop()
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            
            dfs(nums, i+1, total, res)
            
        dfs(candidates, 0, 0, [])
        return ans