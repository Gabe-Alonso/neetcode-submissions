# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists or len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        if len(lists) == 2:
            return self.mergeLists(lists[0], lists[1])
        else:
            newList = lists
            while len(newList) != 1:
                curList = []
                for i in range(0, len(newList), 2):
                    if i < len(newList) - 1:
                        curList.append(self.mergeKLists([newList[i], newList[i + 1]]))
                    else:
                        curList.append(newList[i])
                newList = curList
            return newList[0]

    def mergeLists(self, l1, l2) -> Optional[ListNode]:
        head = ListNode()
        cur = head
        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1
                l1 = l1.next
            else:
                cur.next = l2
                l2 = l2.next
            cur = cur.next
        if not l2 and l1:
            cur.next = l1
        if not l1 and l2:
            cur.next = l2
        return head.next