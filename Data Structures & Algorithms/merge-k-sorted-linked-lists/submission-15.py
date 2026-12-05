# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        res = None
        def mergedTwo(l1, l2):
            dummy = ListNode(0)
            ptr = dummy
            while l1 and l2:
                if l1.val < l2.val:
                    dummy.next = l1
                    l1 = l1.next
                else:
                    dummy.next = l2
                    l2 = l2.next
                dummy = dummy.next
            
            if l1:
                dummy.next = l1
            if l2:
                dummy.next = l2
            dummy = dummy.next
            return ptr.next
        res = None
        while lists:
            res = mergedTwo(res, lists.pop())
        return res
            

                
                

            
        