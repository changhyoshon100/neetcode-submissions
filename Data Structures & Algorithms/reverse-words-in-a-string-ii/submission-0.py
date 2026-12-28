class Solution:
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        i,j = 0, len(s) - 1

        while i < j:
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1

        j,k,temp = 0,0,0
        for i in range(len(s)):
            if s[i] == " ":
                k = i - 1
                temp = i + 1

            while j < k:
                s[j], s[k] = s[k], s[j]
                j += 1
                k -= 1
            j = temp
        k = len(s) - 1
        while j < k:
            s[j], s[k] = s[k], s[j]
            j += 1
            k -= 1
        

                







