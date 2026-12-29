class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)
        ptr = dummy

        while list1 and list2:
            val1 = list1.val
            val2 = list2.val

            if val1 < val2:
                dummy.next = list1
                dummy = dummy.next
                list1 = list1.next
            else:
                dummy.next = list2
                dummy = dummy.next
                list2 = list2.next

        if list1:
            dummy.next = list1

        if list2:
            dummy.next = list2

        return ptr.next