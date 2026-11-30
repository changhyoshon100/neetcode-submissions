class Solution:
    def isValid(self, s: str) -> bool:
        mp = {
            "]":"[",
            "}":"{",
            ")":"("
        }
        stack = []
        for ch in s:
            if ch not in mp:
                stack.append(ch)
            else:
                if not stack: return False
                if mp[ch] != stack.pop():
                    return False
        return True if not stack else False