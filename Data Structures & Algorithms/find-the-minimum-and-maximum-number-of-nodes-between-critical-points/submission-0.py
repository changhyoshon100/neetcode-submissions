# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        ptr = head.next
        if not ptr.next:
            return [-1,-1]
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
                # print(back.val, mid.val, ahead.val, idx, pivot)
                if pivot != 0:
                    mindis = min(mindis, idx - pivot)
                    maxdis = max(idx - smallest, mindis)

                    
                # print(mindis, maxdis)

                pivot = idx
                smallest = min(smallest, pivot)

            ahead = ahead.next
            mid = mid.next
            back = back.next
            idx += 1
        if mindis == float('inf') and maxdis == float('-inf'):
            return [-1,-1]
        return [mindis, maxdis]
        


            


            