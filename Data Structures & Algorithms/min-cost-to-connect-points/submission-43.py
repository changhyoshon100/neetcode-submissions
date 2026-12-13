from collections import defaultdict

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        mp = defaultdict(list)
        for i in range(len(points)):
            x,y = points[i][0], points[i][1]
            for j in range(i+1, len(points)):
                x2,y2 = points[j][0], points[j][1]
                dist = abs(x2 - x) + abs(y2 - y)
                mp[i].append((j, dist))
                mp[j].append((i, dist))

        minH = []
        minH.append((0,0)) # dist, origin
        heapq.heapify(minH)
        visit = set()
        res = 0
        while minH:
            dist, origin = heapq.heappop(minH)
            if origin in visit:
                continue
            visit.add(origin)
            res += dist
            if len(visit) == len(points):
                return res
            
            for nei, dist2 in mp[origin]:
                heapq.heappush(minH, (dist2, nei))



            

