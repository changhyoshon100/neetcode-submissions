class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        red = defaultdict(list)
        blue = defaultdict(list)

        for a,b in redEdges:
            red[a].append(b)
        
        for a,b in blueEdges:
            blue[a].append(b)
        
        answer = [-1 for i in range(n)]
        visit = set()
        queue = deque()
        queue.append((0,0,None))
        visit.add((0,None))
        while queue:
            node, length, color = queue.popleft()
            if answer[node] == -1:
                answer[node] = length

            if color != "RED":
                for nei in red[node]:
                    if (nei, "RED") not in visit:
                        visit.add((nei,"RED"))
                        queue.append((nei, length + 1, "RED"))
                        
            if color != "BLUE":
                for nei in blue[node]:
                    if (nei, "BLUE") not in visit:
                        visit.add((nei, "BLUE"))
                        queue.append((nei, length + 1, "BLUE"))

        return answer






        