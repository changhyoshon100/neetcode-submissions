class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def pali(subs):
            i,j = 0, len(subs) - 1
            while i < j:
                if subs[i] != subs[j]:
                    return False

                i += 1
                j -= 1
            return True
        res = []
        subsets = []
        def dfs(i):
            if i == len(s):
                cp = subsets.copy()
                res.append(cp)
                return 
            
            for j in range(i, len(s)):
                subs = s[i:j+1]
                if pali(subs):
                    subsets.append(subs)
                    dfs(j+1)
                    subsets.pop()
            
        dfs(0)
        return res


