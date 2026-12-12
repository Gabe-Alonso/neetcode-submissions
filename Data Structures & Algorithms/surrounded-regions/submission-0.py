from collections import deque

class Solution:
    def solve(self, grid: List[List[str]]) -> None:
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        for row in range(1, len(grid) - 1):
            for column in range(1, len(grid[0]) - 1):
                # print(f'Searching: [{row}, {column}]: {grid[row][column]}')
                if grid[row][column] == "O":
                    q = deque([[row, column]])
                    converts = set()
                    convert = True
                    while len(q) > 0:
                        cur = q.pop()
                        # print(cur)
                        y, x = cur[0], cur[1]
                        converts.add((y, x))
                        
                        for dx, dy in directions:
                            if (dy + y == 0 or dy + y == len(grid) - 1 or dx + x == 0 or dx + x == len(grid[0]) - 1) and grid[dy + y][dx + x] == "O":
                                q = deque([])
                                convert = False
                                break
                            elif (dy + y, dx + x) not in converts and 1 <= dy + y <= len(grid) - 2 and 1 <= dx + x <= len(grid[0]) - 2 and grid[dy + y][dx + x] == "O":
                                q.append([dy + y, dx + x])
                                
                                
                    # print(converts)
                    if convert:
                        for y, x in converts:
                            grid[y][x] = "X"