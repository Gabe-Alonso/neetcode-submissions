# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = -1000
        def dfs(node) -> int:
            if not node:
                return 0
            nonlocal res
            l = 0
            r = 0
            if node.left:
                l = dfs(node.left)
            if node.right:
                r = dfs(node.right)
            res = max(node.val, node.val + l, node.val + r, node.val + l + r, res)
            return max(node.val, node.val + l, node.val + r)
        dfs(root)

        return res