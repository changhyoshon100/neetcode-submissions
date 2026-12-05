class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        mp = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

        res = []
        subsets = []

        def backtrack(i):
            if i == len(digits):
                cp = subsets.copy()
                res.append(''.join(cp))
                return 
            
            for nei in mp[digits[i]]:
                subsets.append(nei)
                backtrack(i+1)
                subsets.pop()
        
        backtrack(0)
        return res
            


       