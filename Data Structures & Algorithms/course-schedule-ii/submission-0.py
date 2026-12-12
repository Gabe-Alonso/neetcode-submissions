class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        taken = set()
        ht = {}
        for i in range(numCourses):
            ht[i] = []
        for i, j in prerequisites:
            ht[i].append(j)
        
        print(ht)

        def dfs(course) -> bool:
            nonlocal curPath
            nonlocal res
            # print(f'Looking at course {course}')
            if course in taken:
                return True
            elif len(ht[course]) == 0:
                taken.add(course)
                res.append(course)
                return True
            curPath.add(course)
            for prereq in ht[course]:
                if prereq in curPath:
                    # print(curPath)
                    return False
                if not dfs(prereq):
                    return False
            taken.add(course)
            res.append(course)
            curPath.remove(course)
            return True

        for i in range(numCourses):
            if i not in taken:
                curPath = set()
                if not dfs(i):
                    return []
        # print(taken)
        
        if len(taken) != numCourses:
            return []
        else:
            return res