# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = -1

        def dfs(node):
            nonlocal k
            nonlocal res
            if not node:
                return
            if node.left:
                dfs(node.left)
            k -= 1
            # print(f'node: {node.val}, k: {k}')
            if k == 0:
                res = node.val
                return
            if node.right:
                dfs(node.right)
        dfs(root)
        return res