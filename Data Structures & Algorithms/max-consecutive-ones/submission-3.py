class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = 0
        res = 0
        for r in range(len(nums)):
            if nums[r] == 0:
                res = max(res, r - l)
                l = r + 1
        res = max(res, len(nums) - l)
        return res

