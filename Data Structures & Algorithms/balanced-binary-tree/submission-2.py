# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True

        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal balanced
            if not node or not balanced:
                return 0
            h1 = dfs(node.left) + 1
            h2 = dfs(node.right) + 1
            
            if abs(h1-h2) > 1:
                balanced = False
            return max(h1, h2)

        dfs(root)
        return balanced