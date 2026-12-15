class Solution:
    def shortestDistance(self, maze: List[List[int]], start: List[int], destination: List[int]) -> int:
        ROWS, COLS = len(maze), len(maze[0])
        distance = [[float('inf') for _ in range(COLS)] for _ in range(ROWS)]

        x,y = start[0], start[1]
        queue = deque()
        queue.append((x,y))
        dirs = [(-1,0),(1,0),(0,1),(0,-1)]
        distance[x][y] = 0
        
        while queue:
            r, c = queue.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                count = 0
                while 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] == 0:
                    nr += dr
                    nc += dc
                    count += 1
                if distance[r][c] + count < distance[nr - dr][nc - dc]:
                    distance[nr - dr][nc - dc] = distance[r][c] + count
                    queue.append((nr - dr, nc - dc))
        x,y = destination
        res = distance[x][y]
        return res if res != float('inf') else -1

                

                    
