class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int:
        memo = {}
        def dfs(x, y, length):
            nonlocal zero, one
            if length > high:
                return 0
            if length in memo:
                return memo[length]
            res = 0    
            if low <= length <= high:
                res = 1    
            
            res += (dfs(x + zero, y, length + zero) + dfs(x, y + one, length + one))
            memo[length] = res
            return res % 1000000007
        
        return dfs(0, 0, 0)


