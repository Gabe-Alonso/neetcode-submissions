# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l3 = ListNode()
        head = l3
        carry = False
        while l1 or l2:
            val = 0
            if l1 and not l2:
                val = l1.val
                l1 = l1.next
            elif l2 and not l1:
                val = l2.val
                l2 = l2.next
            else:    
                val = l1.val + l2.val
                l1 = l1.next
                l2 = l2.next
            l3.next = ListNode()
            l3 = l3.next
            if carry:
                val += 1
            if val >= 10:
                carry = True
                val = val % 10
            else:
                carry = False
            l3.val = val
        if carry:
            l3.next = ListNode(1)
        if not head.next:
            return head
        return head.next
        
