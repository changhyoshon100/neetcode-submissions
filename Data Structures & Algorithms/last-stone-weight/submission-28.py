class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1: return stones[0]
        stones = [i * -1 for i in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            a = heapq.heappop(stones)
            b = heapq.heappop(stones)

            val = abs(a - b)
            if val == 0:
                continue
            heapq.heappush(stones, val * -1)
        return stones[0] * -1 if stones else 0