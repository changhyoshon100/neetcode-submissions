class Solution:
    def mySqrt(self, x: int) -> int:
        val = 0
        for i in range(x + 1):
            if i ** 2 > x:
                return val
            val = i
        return val