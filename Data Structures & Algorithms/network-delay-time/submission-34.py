class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        mp = defaultdict(list)

        for s,d,p in times:
            mp[s].append((p,d))
        res = 0
        minH = []
        minH.append((0, k))
        visit = set()
        while minH:
            w1, n1 = heapq.heappop(minH)
            
            if n1 in visit:
                continue
            visit.add(n1)
            res = w1
            
            for w2, n2 in mp[n1]:
                heapq.heappush(minH, (w1 + w2, n2))
        
        if len(visit) == n:
            return res
        return -1
