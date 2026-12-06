class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        mp = defaultdict(list)

        for crs, pre in edges:
            mp[crs].append(pre)
            mp[pre].append(crs)

        cycle = set()
        visit = set()

        def dfs(crs,prev):
            if crs in cycle:
                return True
            if crs in visit:
                return True
            
            cycle.add(crs)
            visit.add(crs)
            for nei in mp[crs]:
                if prev == nei:
                    continue
                dfs(nei, crs)
            cycle.remove(crs)
            

            return True
        ans = 0
        for i in range(n):
            if i not in visit:
                dfs(i,-1)
                ans += 1
        return ans
                






