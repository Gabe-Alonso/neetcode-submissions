class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    q = deque()
                    q.append([r, c])
                    while q:
                        y, x = q.popleft()
                        for dy, dx in directions:
                            if 0 <= dy + y < len(grid) and 0 <= dx + x < len(grid[0]) and grid[dy + y][dx + x] > grid[y][x] + 1:
                                grid[dy + y][dx + x] = grid[y][x] + 1
                                q.append([dy + y, dx + x])