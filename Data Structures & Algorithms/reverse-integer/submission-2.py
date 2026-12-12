class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        minus = 1
        scope = [-2**31, 2**31 - 1]
        if x < 0:
            x = abs(x)
            minus = -1
        while x > 0:
            remain = x % 10
            x = x // 10
            res = res * 10 + remain

        total = res * minus
        if not (scope[0] <= total <= scope[1]): return 0
        return total
        