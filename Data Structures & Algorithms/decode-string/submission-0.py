class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        res = ""
        number = 0
        for i in range(len(s)):
            if s[i].isdigit():
                number = number * 10 + int(s[i])
            elif s[i] == '[':
                count_stack.append(number)
                string_stack.append(res)
                number = 0
                res = ""
            elif s[i] == ']':
                temp = res
                time = count_stack.pop()
                res = string_stack.pop()
                res += temp * time
            else:
                res += s[i]
        return res