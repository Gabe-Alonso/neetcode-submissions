from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pSet = set()
        aSet = set()
        res = []
        directions = [[1, 0], [-1, 0], [0, -1], [0, 1]]
        q = deque([])
        for x in range(len(heights[0])):
            pSet.add((0, x))
            q.append((0, x))
        for y in range(len(heights)):
            pSet.add((y, 0))
            q.append((y, 0))
        while len(q) > 0:
            y, x = q.popleft()
            for dy, dx in directions:
                if (dy + y, dx + x) not in pSet and 0 <= dy + y < len(heights) and 0 <= dx + x < len(heights[0]) and heights[dy + y][dx + x] >= heights[y][x]:
                    pSet.add((dy + y, dx + x))
                    q.append((dy + y, dx + x))

        q = deque([])
        xMax = len(heights[0]) - 1
        yMax = len(heights) - 1
        for x in range(len(heights[0])):
            aSet.add((yMax, x))
            q.append((yMax, x))
        for y in range(len(heights)):
            aSet.add((y, xMax))
            q.append((y, xMax))
        while len(q) > 0:
            y, x = q.popleft()
            for dy, dx in directions:
                if (dy + y, dx + x) not in aSet and 0 <= dy + y < len(heights) and 0 <= dx + x < len(heights[0]) and heights[dy + y][dx + x] >= heights[y][x]:
                    aSet.add((dy + y, dx + x))
                    q.append((dy + y, dx + x))
        
        for y, x in pSet:
            if (y, x) in aSet:
                res.append([y, x])
        return res
        
