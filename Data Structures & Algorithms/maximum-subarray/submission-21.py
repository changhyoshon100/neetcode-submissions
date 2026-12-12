class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l = 0
        res = 0
        ans = float('-inf')
        for r in range(len(nums)):
            res += nums[r]
            ans = max(res, ans)
            if res <= 0:
                res = 0
                l = r
        
        return ans if ans >= 0 else max(nums)



    
