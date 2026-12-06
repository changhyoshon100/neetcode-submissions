class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(-1,0),(1,0),(0,-1),(0,1)]
        pac = set()
        atl = set()
        pacQ = deque()
        atlQ = deque()
        ROWS, COLS = len(heights), len(heights[0])
        for r in range(ROWS):
            for c in range(COLS):
                if r == 0 or c == 0:
                    pacQ.append((r,c,heights[r][c]))
                    pac.add((r,c))
                if r == ROWS - 1 or c == COLS - 1:
                    atlQ.append((r,c,heights[r][c]))
                    atl.add((r,c))
        
        def bfs(queue, visit):
            while queue:
                r,c,h = queue.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
                        continue
                    if (nr, nc) in visit or heights[nr][nc] < h:
                        continue
                    visit.add((nr, nc))
                    queue.append((nr,nc,heights[nr][nc]))

        bfs(pacQ, pac)
        bfs(atlQ, atl)
        res = []
        
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append((r,c))
        return res

                

        

