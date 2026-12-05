class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        def dfs(res, total, i):
            if total == target:
                cp = res.copy()
                ans.append(cp)
                return 
            if total > target or i >= len(nums): 
                return 
            
            res.append(nums[i])
            dfs(res, total + nums[i], i)
            res.pop()
            dfs(res, total, i+1)
        
        dfs([], 0, 0)
        return ans
        # n * 2 ** n 
        # 2 ** n