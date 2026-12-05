class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        arr = []
        for x,y in points:
            dist = x ** 2 + y ** 2
            arr.append((dist, x, y))
        heapq.heapify(arr)
        res = []
        while len(res) < k:
            dist, x, y = heapq.heappop(arr)
            res.append((x,y))
        return res

