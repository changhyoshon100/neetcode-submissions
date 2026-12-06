class Solution:
    def countSubstrings(self, s: str) -> int:
        # s = 'aba'
        # -> a, b, a, aba
        res = 0
        for i in range(len(s)):
            # case 1
            l,r = i,i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

            # case 2
            l,r = i,i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
        return res

