class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums: return -1
        if len(nums) == 1 and target != nums[0]: return -1
        elif len(nums) == 1 and target == nums[0]: return 0
        res = float('inf')
        def findLowestIdx(arr):
            nonlocal res
            left, right = 0, len(arr) - 1
            
            while left <= right:
                mid = (left + right) // 2
                pivot = arr[right]
                if arr[mid] < pivot:
                    right = mid
                else:
                    left = mid + 1
            return right

        pvIdx = findLowestIdx(nums)
        if pvIdx == float('inf'): return -1
        arr1 = nums[:pvIdx]
        arr2 = nums[pvIdx:]

        def binarySearch(arr):
            left, right = 0, len(arr) - 1
            while left <= right:
                mid = (left + right) // 2
                if arr[mid] == target:
                    return mid
                elif arr[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1

        val1 = binarySearch(arr1)
        val2 = binarySearch(arr2)
        if val1 == -1 and val2 == -1:
            return -1
        elif val2 == -1:
            return val1
        else:
            return val2 + len(arr1)


        


                
                

        