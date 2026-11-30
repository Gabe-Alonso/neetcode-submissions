# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        l1 = list1
        l2 = list2
        head = ListNode()
        l3 = head
        while l1 or l2:
            if l1 and not l2:
                l3.next = l1
                l1 = l1.next
            elif l2 and not l1:
                l3.next = l2
                l2 = l2.next
            elif l1.val <= l2.val:
                l3.next = l1
                l1 = l1.next
            else:
                l3.next = l2
                l2 = l2.next
            l3 = l3.next
        return head.next