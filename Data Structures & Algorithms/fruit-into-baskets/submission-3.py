class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        bucket = defaultdict(int)
        l = 0
        res = 0
        for r in range(len(fruits)):
            bucket[fruits[r]] += 1
            
            while len(bucket) > 2:
                bucket[fruits[l]] -= 1
                if bucket[fruits[l]] == 0:
                    del bucket[fruits[l]]
                l += 1
            res = max(res, r - l + 1)
        return res
