# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None

        def merge(n1, n2) -> ListNode:
            n3 = head = ListNode()
            while n1 and n2:
                if n1.val <= n2.val:
                    n3.next = n1
                    n1 = n1.next
                else:
                    n3.next = n2
                    n2 = n2.next
                n3 = n3.next
            if n1 and not n2:
                n3.next = n1
            if n2 and not n1:
                n3.next = n2

            return head.next
        while len(lists) > 1:
            nextGen = []
            for i in range(0, len(lists), 2):
                if i < len(lists) - 1:
                    nextGen.append(merge(lists[i], lists[i + 1]))
                else:
                    nextGen.append(lists[i])
            lists = nextGen
        return lists[0]

        