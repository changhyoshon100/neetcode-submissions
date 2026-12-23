class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        total = sum(arr[:k]) / k
        cnt = 0
        l = 0
        if total >= threshold:
            cnt += 1
        for r in range(k, len(arr)):
            total += (arr[r] - arr[l]) / k
            if total >= threshold:
                cnt += 1
            l += 1
        return cnt
            