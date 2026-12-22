class Solution:
    def shortestDistance(self, maze: List[List[int]], start: List[int], destination: List[int]) -> int:
        ROWS, COLS = len(maze), len(maze[0])
        
        board = [[float('inf') for _ in range(COLS)] for _ in range(ROWS)]
        queue = deque()
        dist = 0        
        queue.append((start[0], start[1]))
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        board[start[0]][start[1]] = 0
        while queue:
            r,c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                step = 0
                while (0 <= nr < ROWS) and (0 <= nc < COLS) and maze[nr][nc] == 0:
                    nr += dr
                    nc += dc
                    step += 1
                nr -= dr
                nc -= dc
                
                if board[nr][nc] > board[r][c] + step:
                    board[nr][nc] = board[r][c] + step
                    queue.append((nr,nc))
        x,y = destination[0], destination[1]
        res = board[x][y]
        return res if res != float('inf') else -1


                    









