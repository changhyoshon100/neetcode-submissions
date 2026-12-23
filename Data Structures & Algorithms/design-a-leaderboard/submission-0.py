class Leaderboard:

    def __init__(self):
        self.mp = defaultdict(list)

    def addScore(self, playerId: int, score: int) -> None:
        if playerId not in self.mp:
            self.mp[playerId] = score
        else:
            self.mp[playerId] += score

    def top(self, K: int) -> int:
        scores = self.mp.values()
        scores = sorted(list(scores))
        
        return sum((scores)[-K:])

    def reset(self, playerId: int) -> None:
       if playerId in self.mp:
        del self.mp[playerId]
        


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)
