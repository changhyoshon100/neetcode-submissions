# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        def sorted(l1, l2):
            ptr = ListNode(0)
            init = ptr
            while l1 and l2:
                if l1.val <= l2.val:
                    ptr.next = l1
                    l1= l1.next	
                elif l1.val > l2.val:
                    ptr.next = l2
                    l2 =l2.next

                ptr = ptr.next
            
            while l1:
                ptr.next =l1
                ptr = ptr.next
                l1 = l1.next
            
            while l2:
                ptr.next=l2
                ptr = ptr.next
                l2 = l2.next
            return init.next		
        
        while len(lists) > 1:
            temp = []
            for i in range(0, len(lists), 2):
                if len(lists) > 1:
                    s_list = sorted(lists.pop(), lists.pop())
                    temp.append(s_list)
            if lists:
                temp.append(lists.pop())
            lists = temp
        return lists[0] if lists else None
                