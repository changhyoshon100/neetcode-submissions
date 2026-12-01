class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        pivot = nums[-1]
        
        while left < right:
            mid = (left + right) // 2
            if nums[mid] <= pivot:
                pivot = nums[mid]
                right = mid
            else:
                left = mid + 1
                
        return pivot
            
