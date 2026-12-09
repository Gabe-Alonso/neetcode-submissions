"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clones = {}
        q = deque([])
        q.append(node)
        seen = set()
        seen.add(node.val)
        while len(q) > 0:
            cur = q.pop()
            # print(cur)
            clones[cur.val] = Node(cur.val)
            if cur:
                for child in cur.neighbors:
                    if child.val not in seen:
                        q.append(child)
                        seen.add(child.val)
        q = deque([])
        q.append(node)
        seen = set()
        seen.add(node.val)
        while len(q) > 0:
            cur = q.pop()
            if cur:
                for child in cur.neighbors:
                    if child.val not in seen:
                        q.append(child)
                        seen.add(child.val)
                    clones[cur.val].neighbors.append(clones[child.val])
        return clones[node.val]