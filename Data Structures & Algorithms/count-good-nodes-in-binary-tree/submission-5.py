# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        def dfs(node, curMax):
            if not node:
                return
            nonlocal res
            # print(f'node: {node.val}, curMax: {curMax}')
            if node.val >= curMax:
                res += 1
                curMax = node.val
            dfs(node.left, curMax)
            dfs(node.right, curMax)
        dfs(root, -101)
        return res
        