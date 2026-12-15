class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        maxBeauty = -1
        oriQuery = defaultdict(int)
        cp = queries.copy()
        for i,v in enumerate(cp):
            oriQuery[v] = i
        queries.sort()
        items.sort()
        res = []
        start = 0
        # print(items)
        for i in range(len(queries)):
            budget = queries[i]
            j = start
            while j < len(items) and items[j][0] <= budget:
                maxBeauty = max(maxBeauty, items[j][1])
                j += 1
            j -= 1
            start = max(start, j)
            if maxBeauty == -1:
                res.append(0)
            else:
                res.append(maxBeauty)
        
        ans = []
        for c in cp:
            idx = queries.index(c)
            ans.append(res[idx])
        return ans















