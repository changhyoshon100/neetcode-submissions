from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        color = [0] * (len(graph))
        queue = deque()
        
        for i in range(len(graph)):
            if color[i] != 0:
                continue
            
            queue.append(i)
            
            color[i] = -1
            while queue:
                node = queue.popleft()
                for nei in graph[node]:
                    if color[nei] == color[node]:
                        return False
                    elif color[nei] == 0:
                        color[nei] = -1 * color[node]
                        queue.append(nei)
        return True