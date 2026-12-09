from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        res = 0
        nextQ = deque([])
        directions = [[1,0], [-1,0], [0,1], [0,-1]]
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                #print(f'Searching: [{r}, {c}]: {grid[r][c]}')
                if grid[r][c] == 2:
                    for dy, dx in directions:
                        if 0 <= dy + r <= len(grid) - 1 and 0 <= dx + c <= len(grid[0]) - 1 and grid[dy + r][dx + c] == 1:
                            nextQ.append([dy + r, dx + c])
        
        while len(nextQ) > 0:
            #print(nextQ)
            res += 1
            curQ = nextQ
            nextQ = deque([])
            #print(curQ)
            #print(nextQ)
            #print()
            while len(curQ) > 0:
                y, x = curQ.pop()
                grid[y][x] = 2
                for dy, dx in directions:
                    if 0 <= dy + y <= len(grid) - 1 and 0 <= dx + x <= len(grid[0]) - 1 and grid[dy + y][dx + x] == 1:
                        grid[dy + y][dx + x] = 2
                        nextQ.append([dy + y, dx + x])
        #print(res)
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    return -1
        return res