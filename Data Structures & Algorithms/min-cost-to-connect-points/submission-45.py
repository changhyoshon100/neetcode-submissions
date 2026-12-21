class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        mp = defaultdict(list)
        for i in range(len(points)):
            x1,y1 = points[i]
            for j in range(i+1, len(points)):
                x2,y2 = points[j]
                dist = abs(x2-x1) + abs(y2-y1)
                mp[i].append((j,dist))
                mp[j].append((i,dist))
        minH = []
        minH.append((0,0))
        heapq.heapify(minH)
        res = 0
        visit = set()
        while minH:
            dist, x1 = heapq.heappop(minH)
            
            if (x1) in visit:
                continue
            visit.add((x1))
            res += dist
            if len(visit) == len(points):
                return res
            
            
            for y1, dist2 in mp[x1]:
                heapq.heappush(minH, (dist2, y1))
            


