from collections import defaultdict
from collections import Counter
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        mp = defaultdict(int)
        res = ""
        word = Counter("balloon")
        
        for c in text:
            if c not in word:
                continue
            mp[c] += 1

        res = 0
        if not list(mp.values()):
            return 0
        while min(list(mp.values())) >= 0:
            mp['b'] -= 1
            mp['l'] -= 2
            mp['o'] -= 2
            mp['n'] -= 1
            res += 1
        return res - 1

