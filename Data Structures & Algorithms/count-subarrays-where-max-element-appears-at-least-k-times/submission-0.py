class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        highest = max(nums)
        occur = 0
        l = 0
        cnt = 0
        for r in range(len(nums)):
            if nums[r] == highest:
                occur += 1
                
            while occur == k:
                cnt += (len(nums) - r)
                if nums[l] == highest:
                    occur -= 1
                l += 1

        return cnt




