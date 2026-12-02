# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        q = deque()
        q.append([root, 0])
        while len(q) > 0:
            cur, depth = q.popleft()
            if len(res) < depth + 1:
                res.append([])
            res[depth].append(cur.val)
            if cur.left:
                q.append([cur.left, depth + 1])
            if cur.right:
                q.append([cur.right, depth + 1])
        return res
