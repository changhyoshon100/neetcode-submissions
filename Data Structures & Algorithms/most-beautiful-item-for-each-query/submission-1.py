class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        maxBeauty = 0
        cp = queries.copy()

        queries.sort()
        items.sort()
        res = {}
        start = 0
        
        for i in range(len(queries)):
            budget = queries[i]
            j = start
            while j < len(items) and items[j][0] <= budget:
                maxBeauty = max(maxBeauty, items[j][1])
                j += 1
            start = max(start, j)
            res[budget] = maxBeauty
        
        ans = []
        for c in cp:
            ans.append(res[c])
        return ans















