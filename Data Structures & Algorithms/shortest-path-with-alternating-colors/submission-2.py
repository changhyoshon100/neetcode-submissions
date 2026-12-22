class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        red = defaultdict(list)
        blue = defaultdict(list)

        for a,b in redEdges:
            red[a].append((b, 'RED'))
        
        for a,b in blueEdges:
            blue[a].append((b, 'BLUE'))
        
        queue = deque()
        queue.append((0,0,None))
        answer = [-1] * (n)
        visit = set()
        while queue:
            node, length, color = queue.popleft()
            if answer[node] == -1:
                answer[node] = length
                
            
            if color != 'RED':
                for nei, color_nei in red[node]:
                    if (nei, color_nei) in visit:
                        continue
                    
                    visit.add((nei, color_nei))
                    queue.append((nei, length + 1, color_nei))
            
            if color != 'BLUE':
                for nei, color in blue[node]:
                    if (nei, 'BLUE') in visit:
                        continue
                    
                    visit.add((nei, 'BLUE'))
                    queue.append((nei, length + 1, 'BLUE'))
            
        return answer



