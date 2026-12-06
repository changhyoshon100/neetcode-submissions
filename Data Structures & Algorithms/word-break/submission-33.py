class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True
        
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s) + 1):
                if s[i:j] in words:
                    dp[i] = dp[j]
                    print(s[i:j],dp[i])
                if dp[0]:
                    return True
        return False
