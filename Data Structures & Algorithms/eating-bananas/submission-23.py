class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        res = float('inf')
        while low <= high:
            hours = 0
            mid = (low + high) // 2
            for p in piles:
                hours += math.ceil(p / mid)
            if hours <= h:
                res = min(mid, res)
                high = mid - 1
            else:
                low = mid + 1
        return res 
            
            


            

