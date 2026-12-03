# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ht = {}
        route1 = []
        route2 = []

        def dfs(node, target, tracker) ->bool:
            if node.val not in ht:
                ht[node.val] = node
            # print(f'node: {node.val}, looking for {target.val}')
            if node.val == target.val:
                tracker.append(node.val)
                return True
            else:
                l = False
                r = False
                if node.left:
                    l = dfs(node.left, target, tracker)
                if l:
                    tracker.append(node.val)
                    return True
                if node.right:
                    r = dfs(node.right, target, tracker)
                if r:
                    tracker.append(node.val)
                    return True
            return False

        
        dfs(root, p, route1)
        dfs(root, q, route2)
        # print(route1)
        # print(route2)
        lca = TreeNode()
        while len(route1) > 0 and len(route2) > 0 and route1[-1] == route2[-1]:
            lca = ht[route1.pop()]
            route2.pop()
        return lca
