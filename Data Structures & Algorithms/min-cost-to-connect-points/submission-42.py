class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        mp = defaultdict(list)

        for i in range(len(points)):
            x,y = points[i]
            for j in range(len(points)):
                x2, y2 = points[j]
                dist = abs(x2 - x) + abs(y2 - y)
                mp[i].append((dist,j))
                mp[j].append((dist,i))
            
        visit = set()
        minH = []
        res = 0
        heapq.heappush(minH, (0,0))
        while minH:
            w1, n1 = heapq.heappop(minH)

            if n1 in visit:
                continue
            res += w1
            visit.add(n1)
            if len(visit) == len(points):
                return res
            
            for w2, n2 in mp[n1]:
                heapq.heappush(minH, (w2, n2))
                