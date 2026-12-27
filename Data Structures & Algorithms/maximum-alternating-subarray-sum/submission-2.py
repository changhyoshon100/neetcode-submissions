class Solution:
    def maximumAlternatingSubarraySum(self, nums: List[int]) -> int:
        pos = float('-inf')
        neg = float('-inf')
        ans = float('-inf')

        for n in nums:
            pos, neg = max(n, neg + n), pos - n
            ans = max(ans, pos, neg)
        return ans