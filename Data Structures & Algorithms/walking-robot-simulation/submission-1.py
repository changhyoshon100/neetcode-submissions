class Solution:
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:
        res = 0
        directions = [(0,1),(1,0),(0,-1),(-1,0)]
        obs = set()
        for ob in obstacles:
            obs.add(tuple((ob[0],ob[1])))
        r,c = 0,0
        walkingDir = 0
        mv_dir = directions[walkingDir]
        
        for command in commands:
            if command == -1:
                walkingDir = (walkingDir + 1) % 4
                continue
            elif command == -2:
                walkingDir = (walkingDir + 3) % 4
                continue
            
            cnt = 0
            
            dr, dc = directions[walkingDir]
            while cnt < command:
                r += dr
                c += dc
                if (r,c) in obs:
                    r -= dr
                    c -= dc
                    break
                cnt += 1
            
            res = max(res, r ** 2 + c ** 2)
            
        return res
            
