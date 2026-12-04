# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Basically the sliding door problem where you go until negative then just kill it and start from the next value

        res = -1001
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
            toSend = max(node.val, node.val + l, node.val + r, 0)
            res = max(res, node.val, node.val + l + r)
            return toSend
        dfs(root)
        return res