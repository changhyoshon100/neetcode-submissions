from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        color = [0] * len(graph)

        for i in range(len(graph)):
            if color[i] != 0:
                continue
            color[i] = -1
            queue = deque()
            queue.append(i)

            while queue:
                node = queue.popleft()
                for nei in graph[node]:
                    if color[node] == color[nei]:
                        return False
                    if color[nei] == 0:
                        queue.append(nei)
                        color[nei] = -1 * color[node]
        return True
                    

            
            