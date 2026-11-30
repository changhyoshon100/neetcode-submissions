class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        zipped = []
        for i in range(len(position)):
            zipped.append((position[i], speed[i]))
        
        zipped = sorted(zipped)
        
        for i in range(len(zipped) - 1, -1, -1):
            time = round((target - zipped[i][0]) / zipped[i][1], 5)
            if stack and stack[-1] >= time:
                continue  
            stack.append(time)
        
        return len(stack)
            

            