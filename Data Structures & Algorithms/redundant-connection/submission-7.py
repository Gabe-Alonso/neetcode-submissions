class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = {}
        for i in range(len(edges)):
            adj[i + 1] = []
        
        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)

        
        def dfs(v) -> bool:
            if len(path) >= 2 and path[-2] == v:
                    return False
            if v in seen:
                path.append(v)
                return True
            else:
                seen.add(v)
                path.append(v)
                for e in adj[v]:
                    if dfs(e):
                        return True
                path.pop()
                seen.remove(v)
                return False
            
        
        for i in range(1, len(edges)):
            
            seen = set()
            path = []
            if dfs(i):
                # print("CYCLE DETECTED")
                cycleSet = set()
                #print(path)
                while path[-1] != i:
                    path.pop()
                cycleSet.add(path.pop())
                while path and path[-1] != i:
                    cycleSet.add(path.pop())
                #print(cycleSet)
                for j in range(len(edges) - 1, 0, -1):
                    v1, v2 = edges[j]
                    if v1 in cycleSet and v2 in cycleSet:
                        return [v1, v2]
        return [0, 0]