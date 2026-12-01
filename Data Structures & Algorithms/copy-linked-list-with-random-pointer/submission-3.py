"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        ht = {None: None}
        cur = head
        while cur:
            ht[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while cur:
            deep = ht[cur]
            deep.next = ht[cur.next]
            deep.random = ht[cur.random]
            cur = cur.next
        return ht[head]