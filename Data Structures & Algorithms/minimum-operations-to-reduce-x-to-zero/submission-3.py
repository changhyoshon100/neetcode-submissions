class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        total = sum(nums)
        target = total - x
        if target == 0: return len(nums)
        l = 0
        val = 0
        res = 0
        for r in range(len(nums)):            
            val += nums[r]
            while l < r and val > target:
                val -= nums[l]
                l += 1
            if val == target:
                res = max(res, r - l + 1)
        if res == 0: return -1
        return len(nums) - res




