# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def dfs(node) -> int:    
            if not root:
                return 0
            nonlocal res
            l = 0
            r = 0
            if node.left:
                l = dfs(node.left)
            if node.right:
                r = dfs(node.right)
            res = max(res, l + r)
            return max(l, r) + 1
        dfs(root)
        return res