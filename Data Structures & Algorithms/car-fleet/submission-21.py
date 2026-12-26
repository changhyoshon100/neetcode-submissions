class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        zipped = []
        for i in range(len(position)):
            arr = [position[i], speed[i]]
            zipped.append(arr)
        
        zipped.sort()
        zipped = zipped[::-1]
        stack = []
        for i in range(len(zipped)):
            distance = target - zipped[i][0]
            time = distance / zipped[i][1]
            if stack and stack[-1] >= time:
                continue
            stack.append(time)
        return len(stack)
            