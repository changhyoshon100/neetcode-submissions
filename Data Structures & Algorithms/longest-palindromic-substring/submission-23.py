class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        # i,i = a,a
        # i,i+1 = a,a
        
        res = ""
        for i in range(len(s)):
            # case 1
            l,r = i,i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > len(res):
                    res = s[l:r + 1]
                l -= 1
                r += 1
            # case 2
            l,r = i,i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > len(res):
                    res = s[l:r + 1]
                l -= 1
                r += 1
        return res



                

            
