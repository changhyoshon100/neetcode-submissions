class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        grumpy_min = defaultdict(int)
        
        for i in range(len(grumpy)):
            grumpy_min[i] = [grumpy[i], customers[i]]

        l,r = 0, 0
        res = 0
        temp = 0
        total_grumpy = 0
        while (r - l + 1) <= minutes:
            if grumpy_min[r][0] == 1:
                temp += grumpy_min[r][1] 
                total_grumpy += grumpy_min[r][1]
                res = max(temp, res)        
            r += 1
        # print(temp, total_grumpy, res)
        for r in range(r, len(grumpy)):
            if grumpy_min[r][0] == 1:
                temp += grumpy_min[r][1] 
                total_grumpy += grumpy_min[r][1] 
                
            if grumpy_min[l][0] == 1:
                temp -= grumpy_min[l][1]
            res = max(temp, res)
            l += 1
        
        holding_grumpy = total_grumpy - res
        return sum(customers) - holding_grumpy
        
        