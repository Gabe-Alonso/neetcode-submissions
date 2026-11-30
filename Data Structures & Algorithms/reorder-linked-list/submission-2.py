# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack = []
        cur = head
        l = 0
        while cur:
            stack.append(cur)
            cur = cur.next
            l += 1
        cur = head
        while l > 0:
            if l > 1:
                temp = cur.next
                cur.next = stack.pop()
                cur = cur.next
                l -= 1
                cur.next = temp
                cur = cur.next
                l -= 1
                if l == 0:
                    cur.next = None
            else:
                cur.next = None
                l -= 1