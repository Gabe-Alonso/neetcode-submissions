class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pSet = set()
        rSet = set()
        res = []
        q = deque()
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        for r in range(len(heights)):
            pSet.add((r, 0))
            q.append([r, 0])
        for c in range(len(heights[0])):
            pSet.add((0, c))
            q.append([0, c])
        while q:
            y, x = q.popleft()
            for dy, dx in directions:
                if 0 <= dy + y < len(heights) and 0 <= dx + x < len(heights[0]) and (dy + y, dx + x) not in pSet and heights[dy + y][dx + x] >= heights[y][x]:
                    pSet.add((dy + y, dx + x))
                    q.append([dy + y, dx + x])

        for r in range(len(heights)):
            rSet.add((r, len(heights[0]) - 1))
            q.append([r, len(heights[0]) - 1])
        for c in range(len(heights[0])):
            rSet.add((len(heights) - 1, c))
            q.append([len(heights) - 1, c])
        while q:
            y, x = q.popleft()
            for dy, dx in directions:
                if 0 <= dy + y < len(heights) and 0 <= dx + x < len(heights[0]) and (dy + y, dx + x) not in rSet and heights[dy + y][dx + x] >= heights[y][x]:
                    rSet.add((dy + y, dx + x))
                    q.append([dy + y, dx + x])
        print(pSet)
        print(rSet)
        for y, x in pSet:
            if (y, x) in rSet:
                res.append([y, x])

        return res