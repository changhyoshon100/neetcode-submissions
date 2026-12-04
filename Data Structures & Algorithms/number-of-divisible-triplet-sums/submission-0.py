class Solution:
    def divisibleTripletCount(self, nums: list[int], d: int) -> int:
        
        res = 0

        for j in range(len(nums)):
            mp = defaultdict(int)
            for k in range(j + 1, len(nums)):
                target = -(nums[j] + nums[k]) % d
                res += mp[target]
                remainder = nums[k] % d
                mp[remainder] += 1

        return res