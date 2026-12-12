class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        seen = set()
        res = 0
        adj = {}
        for i in range(n):
            adj[i] = []
        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
            
        # print(adj)
        def dfs(v):
            nonlocal adj
            nonlocal seen
            seen.add(v)
            for e in adj[v]:
                if e not in seen:
                    dfs(e)
                    
        for v in adj.keys():
            if v not in seen:
                res += 1
                dfs(v)
        return res
