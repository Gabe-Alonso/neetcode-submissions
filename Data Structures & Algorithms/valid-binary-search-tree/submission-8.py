# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

import math
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, lBound, rBound) -> bool:
            if not node:
                return True
            if node.val <= lBound or node.val >= rBound:
                return False
            return dfs(node.left, lBound, node.val) and dfs(node.right, node.val, rBound) 
        return dfs(root, -math.inf, math.inf)