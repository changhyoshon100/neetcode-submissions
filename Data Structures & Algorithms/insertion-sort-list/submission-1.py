# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arr = []
        curr = head
        while curr:
            arr.append(curr.val)
            curr = curr.next
        
        arr.sort()
        dummy = ListNode(float('-inf'))
        ptr = dummy
        for a in arr:
            node = ListNode(a)
            dummy.next = node
            dummy = dummy.next
        return ptr.next
            