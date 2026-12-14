# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        ptr = head.next
        res = []
        back = head
        mid = ptr
        ahead = ptr.next
        def critical(first, node, last):
            if ((first.val < node.val and node.val > last.val) 
                or (last.val > node.val and node.val < first.val)):
                return True
            return False
        idx = 1
        pivot = 0
        mindis = float('inf')
        maxdis = float('-inf')
        smallest = float('inf')
        while ahead:            
            if critical(back, mid, ahead):
                if pivot != 0:
                    mindis = min(mindis, idx - pivot)
                    maxdis = max(idx - smallest, mindis)
                pivot = idx
                smallest = min(smallest, pivot)

            ahead = ahead.next
            mid = mid.next
            back = back.next
            idx += 1
        if mindis == float('inf') and maxdis == float('-inf'):
            return [-1,-1]
        return [mindis, maxdis]
        


            


            