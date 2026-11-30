# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        stack = []
        cur = head
        while cur:
            stack.append(cur)
            cur = cur.next
        rL = None
        rN = None
        for _ in range(n - 1):
            rN = stack.pop()
        stack.pop()
        if len(stack) > 0:
            stack[-1].next = rN
        else:
            head = rN
        return head