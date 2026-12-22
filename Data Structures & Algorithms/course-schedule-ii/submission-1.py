class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preRecs = {}
        for i in range(numCourses):
            preRecs[i] = []
        for c, pre in prerequisites:
            preRecs[c].append(pre)
        
        finished = set()
        res = []

        def dfs(c) -> bool:
            # print(c)
            if not preRecs[c]:
                finished.add(c)
                res.append(c)
                return True
            else:
                path.add(c)
                for pre in preRecs[c]:
                    if pre in path:
                        # print(f'pre: {pre}')
                        # print(path)
                        # print("Found a loop")
                        return False
                    if pre not in finished:
                        if not dfs(pre):
                            # print("prereq cant be finished")
                            return False
                path.remove(c)
                finished.add(c)
                res.append(c)
                return True
                

        for i in range(numCourses):
            # print(i)
            path = set()
            if i not in finished:
                if not dfs(i):
                    # print(len(finished))
                    return []

        return res