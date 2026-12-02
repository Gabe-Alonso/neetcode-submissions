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
            nonlocal res
            if not node:
                return 0
            l = 0
            r = 0
            if node.left:
                l = dfs(node.left) + 1
            if node.right:
                r = dfs(node.right) + 1
            d = l + r
            # print(f'node: {node.val}, l: {l}, r: {r}')
            res = max(res, d)
            return max(l, r)
        dfs(root)
        return res