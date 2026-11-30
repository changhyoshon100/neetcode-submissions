class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, buttom = 0, len(matrix) - 1
        row = -1
        
        while top <= buttom:
            mid = (top + buttom) // 2
            if matrix[mid][-1] >= target and matrix[mid][0] <= target:
                row = mid
                break
            elif matrix[mid][-1] < target:
                top = mid + 1
            else:
                buttom = mid - 1
        if row == -1:
            return False
        left, right = 0, len(matrix[0]) - 1
        col = -1
        while left <= right:
            mid = (left + right) // 2
            if matrix[row][mid] < target:
                left = mid + 1
            elif matrix[row][mid] > target:
                right = mid - 1
            else:
                return True
        return False

        
            


                