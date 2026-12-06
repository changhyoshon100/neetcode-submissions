class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        mp = defaultdict(list)

        for s,d,p in times:
            mp[s].append((p,d))
        
        queue = []
        queue.append((0,k))
        
        res = 0
        visit = set()
        while queue:
            w1, n1 = heapq.heappop(queue)
            
            if n1 in visit:
                continue
            visit.add(n1)
            res = w1

            for w2, n2 in mp[n1]:
                heapq.heappush(queue, (w1 + w2, n2))
        
        if len(visit) == n:
            return res
        return -1

