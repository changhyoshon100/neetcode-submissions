class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        mp = defaultdict(list)
        
        for a,b in prerequisites:
            mp[a].append(b)
        
        visit = set()
        cycle = set()

        def dfs(crs,target,visit):
            if crs == target:
                return -1
            
            if crs in visit:
                if target in visit:
                    return -1
                return 0

            visit.add(crs)    
            for nei in mp[crs]:
                temp = dfs(nei, target,visit)
                if temp == -1:
                    return -1

            return 0

        res = [False] * len(queries)
        temp = float('inf')
        for i in range(len(queries)):
            crs, pre = queries[i]
            temp = dfs(crs,pre,set())
            if temp == -1:
                res[i] = True
        return res
        
        
