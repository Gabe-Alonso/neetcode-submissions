from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                # print(f'Searching: [{row}, {column}]: {grid[row][column]}')
                if grid[row][column] == 1:
                    area = 0
                    # print(f'island found')
                    q = deque([[row, column]])
                    while len(q) > 0:
                        cur = q.pop()
                        # print(cur)
                        y, x = cur[0], cur[1]
                        if grid[y][x] == 1:
                            grid[y][x] = 0
                            area += 1
                        for dx, dy in directions:
                            if 0 <= dy + y <= len(grid) - 1 and 0 <= dx + x <= len(grid[0]) - 1 and grid[dy + y][dx + x] == 1:
                                q.append([dy + y, dx + x])
                    res = max(res, area)
        return res