class MinStack:

    def __init__(self):
        self.arr = []
        self.mn = []
        self.minVal = float('inf')

    def push(self, val: int) -> None:
        self.arr.append(val)
        if not self.mn:
            self.mn.append(val)
        else:
            self.minVal = min(val, self.mn[-1])
            self.mn.append(self.minVal)

    def pop(self) -> None:
        if self.arr:
            self.arr.pop()
            self.mn.pop()
        

    def top(self) -> int:
        return self.arr[-1]
        
    def getMin(self) -> int:
        return self.mn[-1]
        
