class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        res = 0
        mp = defaultdict(int)
            
        for R in range(len(s)):
            mp[s[R]] += 1
            while (R - L - max(mp.values())) >= k:
                mp[s[L]] -= 1
                L += 1
            res = max(R - L + 1, res)
        return res
            


            
