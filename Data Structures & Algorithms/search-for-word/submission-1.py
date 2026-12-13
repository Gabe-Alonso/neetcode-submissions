class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(coords, ind) -> bool:
            nonlocal word
            nonlocal board
            nonlocal directions
            nonlocal visited
            y, x = coords
            if (y, x) in visited:
                return False
            visited.add((y, x))
            # print(f"({y},{x}): {board[y][x]}, ind: {ind}")
            if ind == len(word) - 1:
                # print("YUP")
                if board[y][x] == word[-1]:
                    return True
                visited.remove((y, x))  
                return False
            else:
                for dy, dx in directions:
                    if 0 <= dy + y <= len(board) - 1 and 0 <= dx + x <= len(board[0]) - 1 and board[dy + y][dx + x] == word[ind + 1]:
                        if dfs([dy + y, dx + x], ind + 1):
                            return True
                visited.remove((y, x))
                return False
        
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    visited = set()
                    if dfs([r,c], 0):
                        return True
        
        return False