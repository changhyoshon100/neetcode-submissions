class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        origin = x
        x = abs(x)
        while x > 0:
            remainder = x % 10
            x = x // 10
            res = res * 10
            res += remainder
        if not (-2**31 <= res <= 2**31 - 1):
            return 0
        return res if origin > 0 else res * -1
            