class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        q = deque([])
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                # print(f'Searching: [{row}, {column}]: {grid[row][column]}')
                if grid[row][column] == 0:
                    # print(f'islands: {res}')
                    q.append([row, column])
        while len(q) > 0:
            cur = q.popleft()
            # print(cur)
            y, x = cur[0], cur[1]
            for dx, dy in directions:
                if 0 <= dy + y <= len(grid) - 1 and 0 <= dx + x <= len(grid[0]) - 1 and grid[dy + y][dx + x] > grid[y][x] + 1:
                    grid[dy + y][dx + x] = grid[y][x] + 1
                    q.append([dy + y, dx + x])