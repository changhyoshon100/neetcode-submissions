class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        maxVal = max(nums)
        minVal = min(nums)

        if minVal != 0: return 0
        length = len(nums)
        nums = set(nums)
        for i in range(maxVal + 2):
            if i not in nums:
                return i

                