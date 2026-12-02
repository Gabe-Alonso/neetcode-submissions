# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        if root and not subRoot or subRoot and not root:
            return False
        found = False
        def dfs(node):
            nonlocal found
            if node.val == subRoot.val:
                attempt = self.isSameTree(node, subRoot)
                if attempt:
                    found = True
                    return
            if node.left:    
                dfs(node.left)
            if node.right:    
                dfs(node.right)

        dfs(root)
        return found




    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p and not q or q and not p:
            return False
        if not p and not q:
            return True
        if self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right):
            return p.val == q.val
        return False