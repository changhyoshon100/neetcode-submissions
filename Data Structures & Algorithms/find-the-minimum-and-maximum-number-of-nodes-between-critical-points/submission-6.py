# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        cur = head
        prev = cur
        cur = cur.next
        ahead = cur.next
        cnt = 0
        while head:
            cnt += 1
            head = head.next
        dp = [0] * (cnt)
        i = 1
        
        if not ahead: return [-1, -1]
        while ahead:
            if (prev.val < cur.val > ahead.val) or (prev.val > cur.val < ahead.val):
                dp[i] = i
            i += 1
            prev = prev.next
            cur = cur.next
            ahead = ahead.next
        res_max = float('-inf')
        res_min = float('inf')
        temp = 0
        
        res = []
        for i,v in enumerate(dp):
            if v != 0:
                res.append(v)
        if not res:
            return [-1,-1]
        res_max = res[-1] - res[0]

        for i in range(len(res)-1):
            res_min = min(res_min, res[i+1] - res[i])
        if res_min == float('inf') or res_max == float('-inf'):
            return [-1,-1]
        return [res_min, res_max]
