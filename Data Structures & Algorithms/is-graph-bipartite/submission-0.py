from collections import deque
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        color = [0] * len(graph)
        queue = deque()

        for i in range(len(graph)):
            if color[i] != 0:
                continue
            queue.append(i)
            
            color[i] = -1
            while queue:
                node = queue.popleft()
                for nei in graph[node]:
                    if color[node] == color[nei]:
                        return False
                    elif not color[nei]:
                        queue.append(nei)
                        color[nei] = -1 * color[node]
        return True

