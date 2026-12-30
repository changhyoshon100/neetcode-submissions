class Solution:
    def bagOfTokensScore(self, tokens: List[int], power: int) -> int:
        left, right = 0, len(tokens) - 1
        tokens.sort(reverse = True)
        score = 0
        res = 0
        ans = 0
        while left <= right:
            if score > 0:
                power += tokens[left]
                left += 1
                score -= 1
            
            while power >= tokens[right] and left <= right:
                power -= tokens[right]
                right -= 1
                score += 1
            ans = max(ans, score)
            if score == 0:
                break
        return ans
            






