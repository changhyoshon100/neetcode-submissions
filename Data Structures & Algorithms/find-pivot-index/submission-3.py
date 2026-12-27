class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums)
        print(total)
        l = 0
        left = 0
        right = total
        if left == right: return 0
        for r in range(len(nums)):
            pivot = nums[r]
            right -= pivot
            left = total - right - pivot
            
            if left == right:
                return r
        return -1
            