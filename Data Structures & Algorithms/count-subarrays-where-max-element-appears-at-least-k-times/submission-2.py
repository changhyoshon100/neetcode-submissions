class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        cnt_max = 0
        res = 0
        l = 0
        max_val = max(nums)
        for r in range(len(nums)):
            if nums[r] == max_val:
                cnt_max += 1
            while cnt_max == k:
                res += (len(nums) - r)
            
                if nums[l] == max_val:
                    cnt_max -= 1
                l += 1
                
               
        return res
