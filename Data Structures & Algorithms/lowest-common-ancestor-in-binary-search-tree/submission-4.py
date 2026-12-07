# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        stack1 = []
        stack2 = []
        ht = {}


        def dfs(node, target, stack) -> bool:
            if not node:
                return False
            ht[node.val] = node
            if node == target:
                stack.append(node.val)
                return True
            else:
                if dfs(node.left, target, stack) or dfs(node.right, target, stack):
                    stack.append(node.val)
                    return True
                return False

        dfs(root, p, stack1)
        dfs(root, q, stack2)
        # print(stack1)
        # print(stack2)

        res = root.val
        while len(stack1) > 0 and len(stack2) > 0 and stack1[-1] == stack2[-1]:
            res = stack1.pop()
            stack2.pop()

        return ht[res]