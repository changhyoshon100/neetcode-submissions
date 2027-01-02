


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 0
        min_len = float('inf')
        for k in strs:
            min_len = min(min_len, len(k))
        res = ""
        for i  in range(min_len):
            ch = strs[0][i]

            for j in range(1, len(strs)):
                if strs[j][i] != ch:
                    return strs[j][:i]

        return strs[0][:min_len]
                    