class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        grumpy_cus = 0
        total_cus = 0

        l = 0
        r = 0
        res = 0
        for i in range(len(customers)):
            if grumpy[i] == 0:
                total_cus += customers[i]
        
        while (r - l + 1) <= minutes and r < len(customers):
            if grumpy[r] == 1:
                grumpy_cus += customers[r]
                res = max(res, grumpy_cus)
            r += 1
        # print(r,l)
        for r in range(r, len(customers)):
            if grumpy[r] == 1:
                grumpy_cus += customers[r]
            if grumpy[l] == 1:
                grumpy_cus -= customers[l]
            res = max(res, grumpy_cus)
            l += 1
            
            
        return total_cus + res
