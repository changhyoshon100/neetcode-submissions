class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        total = 0
        min_val = float('inf')
        neg_cnt = 0
        for row in matrix:
            for c in row:
                total += abs(c)
                min_val = min(min_val, abs(c))
                if c < 0:
                    neg_cnt += 1
        
        if neg_cnt % 2 == 1:
            return total - 2 * min_val
        else:
            return total
                
