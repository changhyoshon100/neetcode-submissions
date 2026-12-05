class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        search = []
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    search.append((r,c))
        
        def dfs(r,c,i):
            if i == len(word):
                return True
            if r == ROWS or c == COLS or r < 0 or c < 0:
                return False
            if (r,c) in visit:
                return False
            if board[r][c] != word[i]:
                return False
            visit.add((r,c))
            found = ( 
                dfs(r+1, c, i+1) or
                dfs(r-1, c, i+1) or
                dfs(r, c+1, i+1) or
                dfs(r, c-1, i+1) 
            )
            visit.remove((r,c))
            return found
        ans = False
        for r,c in search:
            visit = set()
            ans = ans or dfs(r,c,0)
        return ans
                