class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp = defaultdict(int)
        l = 0
        res = 0
        for r in range(len(s)):
            while s[r] in mp:
                del mp[s[l]]
                l += 1
            mp[s[r]] += 1
            res = max(r - l + 1, res)
        return res

