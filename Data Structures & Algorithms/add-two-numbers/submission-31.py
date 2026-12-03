# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        dummy = ListNode(0)
        ptr = dummy
        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            if l1:
                l1 = l1.next
            val2 = l2.val if l2 else 0
            if l2:
                l2 = l2.next
            total = val1 + val2 + carry
            remainder = total % 10
            dummy.next = ListNode(remainder)
            dummy = dummy.next
            carry = total // 10 
            
        return ptr.next


            