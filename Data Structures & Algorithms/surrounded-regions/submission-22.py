class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        queue = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1:
                    if board[r][c] == "O":
                        queue.append((r,c))

        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        edge = set()
        while queue:
            r,c = queue.popleft()
            edge.add((r,c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
                    continue
                if board[nr][nc] == "X":
                    continue
                if (nr, nc) in edge:
                    continue
                queue.append((nr,nc))
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in edge and board[r][c] == 'O':
                    board[r][c] = 'X'
            

