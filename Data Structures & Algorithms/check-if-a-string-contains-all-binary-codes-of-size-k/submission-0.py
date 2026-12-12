class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        unique = set()
        l = 0
        for r in range(k, len(s) + 1):
            unique.add((s[l:r]))
            l += 1

        # print(unique)
        total = len(list(unique))
        if total < 2 ** k:
            return False
        return True

