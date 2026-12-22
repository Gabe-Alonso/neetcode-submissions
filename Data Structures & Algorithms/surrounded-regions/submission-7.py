class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        def dfs(r, c):
            q = deque()
            q.append([r, c])
            while q:
                y, x = q.popleft()
                for dy, dx in directions:
                    if 0 <= dy + y < len(board) and 0 <= dx + x < len(board[0]) and board[dy + y][dx + x] == "O":
                        board[dy + y][dx + x] = "S"
                        q.append([dy + y, dx + x])
        for i in range(len(board[0])):
            if board[0][i] == "O":
                board[0][i] = "S"
                dfs(0, i)
            if board[len(board) - 1][i] == "O":
            
                board[len(board) - 1][i] = "S"
                dfs(len(board) - 1, i)
        for i in range(len(board)):
            if board[i][0] == "O":
             
                board[i][0] = "S"
                dfs(i, 0)
            if board[i][len(board[0]) - 1] == "O":
              
                board[i][len(board[0]) - 1] = "S"
                dfs(i, len(board[0]) - 1)

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"
        