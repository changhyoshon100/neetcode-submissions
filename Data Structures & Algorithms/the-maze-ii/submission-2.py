class Solution:
    def shortestDistance(self, maze: List[List[int]], start: List[int], destination: List[int]) -> int:
        m,n = len(maze), len(maze[0])
        distance = [[float('inf')] * n for _ in range(m)]
        distance[start[0]][start[1]] = 0
        dirs =[(0,1),(0,-1),(-1,0),(1,0)]
        queue = deque([(start[0], start[1])])

        while queue:
            sr, sc = queue.popleft()
            for dr, dc in dirs:
                x, y = sr + dr, sc + dc
                count = 0
                while 0 <= x < m and 0 <= y < n and maze[x][y] == 0:
                    x += dr
                    y += dc
                    count += 1
                if distance[sr][sc] + count < distance[x - dr][y - dc]:
                    distance[x - dr][y - dc] = distance[sr][sc] + count
                    queue.append((x - dr, y - dc))
        res = distance[destination[0]][destination[1]]
        return -1 if res == float('inf') else res
        