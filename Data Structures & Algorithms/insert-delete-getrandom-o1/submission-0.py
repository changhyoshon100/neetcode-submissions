import random
class RandomizedSet:

    def __init__(self):
        self.hashSet = set()
        self.arr = []

    def insert(self, val: int) -> bool:
        if val in self.hashSet:
            return False
        self.hashSet.add(val)
        self.arr.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val in self.hashSet:
            self.hashSet.remove(val)
            self.arr.remove(val)
            return True
        return False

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