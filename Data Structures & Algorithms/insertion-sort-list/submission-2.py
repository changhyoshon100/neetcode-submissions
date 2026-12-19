# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        arr = []
        while curr:
            arr.append(curr.val)
            curr = curr.next
        arr.sort()
        
        dummy = ListNode(0)
        ptr = dummy
        for a in arr:
            dummy.next = ListNode(a)
            dummy = dummy.next
        return ptr.next