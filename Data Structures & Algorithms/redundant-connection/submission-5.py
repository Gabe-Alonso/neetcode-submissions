class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = {}

        for x1, x2 in edges:
            if x1 in adj:
                adj[x1].append(x2)
            else:
                adj[x1] = [x2]
            if x2 in adj:
                adj[x2].append(x1)
            else:
                adj[x2] = [x1]
        # print(adj)

        def dfs(v) -> bool:
            nonlocal cycleList
            nonlocal cycleSet
            nonlocal adj
            # print(v)
            # print(f'cycleList: {cycleList}')
            if len(cycleList) > 1 and cycleList[-2] == v:
                return False
            else:
                if v in cycleSet:
                    cycleList.append(v)
                    return True
                else:
                    cycleList.append(v)
                    cycleSet.add(v)
                    for e in adj[v]:
                        if dfs(e):
                            return True
                    cycleList.pop()
                    cycleSet.remove(v)
                    return False
            

        for v in adj.keys():
            # print(f'Starting from {v}')
            cycleList = []
            cycleSet = set()
            if dfs(v):
                cycleSet = set()
                start = cycleList[-1]
                cycleSet.add(start)
                cycleList.pop()
                while cycleList[-1] != start:
                    cycleSet.add(cycleList[-1])
                    cycleList.pop()
                for v1, v2 in reversed(edges):
                    if v1 in cycleSet and v2 in cycleSet:
                        return [min(v1, v2), max(v1, v2)]



        return []