class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {}
        for i in range(n):
            adj[i] = []
        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
        
        def dfs(v, last):
            nonlocal seen
            nonlocal cycle
            nonlocal adj
            seen.add(v)
            for e in adj[v]:
                if e in seen and e != last:
                    cycle = True
                    return
                elif e not in seen:
                    dfs(e, v)

        seen = set()
        cycle = False
        dfs(0, -1)
        if len(seen) != n:
            return False
        if cycle:
            return False

        return True