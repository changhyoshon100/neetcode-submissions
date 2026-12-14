class Solution:
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:
        res = 0
        x,y = 0,0
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        loc = 0
        obs = set(map(tuple,obstacles))
        for c in commands:
            if c == -1:
                loc += 1
                loc %= 4
            elif c == -2:
                loc -= 1
                loc %= 4
            else:
                dx, dy = directions[loc]
                
                for _ in range(c):
                    if (x + dx, y + dy) in obs:
                        break
                    x += dx
                    y += dy

            
                    res = max(res, x ** 2 + y ** 2)
        return res


        
                
                
