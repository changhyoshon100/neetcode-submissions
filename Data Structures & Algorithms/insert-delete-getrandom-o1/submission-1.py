import random
class RandomizedSet:

    def __init__(self):
        self.hashMap = {}
        self.arr = []

    def insert(self, val: int) -> bool:
        if val in self.hashMap:
            return False
        self.hashMap[val] = len(self.arr)
        self.arr.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.hashMap:
            return False
        
        idx = self.hashMap[val]
        lastVal = self.arr[-1]
        
        self.arr[idx] = lastVal
        self.hashMap[lastVal] = idx
        self.arr.pop()

        del self.hashMap[val]
        return True


    def getRandom(self) -> int:
        leng = len(self.arr)
        idx = random.randint(0, leng - 1)
        val = self.arr[idx]
        return val


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()