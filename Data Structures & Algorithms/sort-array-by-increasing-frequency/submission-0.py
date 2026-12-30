class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        mp = defaultdict(int)
        for i,v in enumerate(nums):
            mp[v] += 1
        
        res = []

        for val, freq in mp.items():
            res.append((freq, val * -1))
        
        res.sort()
        
        ans = []
        for r in res:
            for j in range(r[0]):
                ans.append(r[1] * -1)
        return ans