class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        mp = defaultdict(list)

        for crs, pre in prerequisites:
            mp[crs].append(pre)
        
        def dfs(crs, result, visit):
            
            if crs == result:
                return -1
            if crs in visit:
                if result in visit:
                    return -1
                return 0
            
            
            for nei in mp[crs]:
                temp = dfs(nei, result, visit)                
                if temp == -1:
                    return -1
                # if temp == 0:
                #     return 0
                visit.add(crs)
            print(visit)
            
            return 0
        
        res = [False] * len(queries)
        temp = float('inf')
        for i in range(len(queries)):
            crs, pre = queries[i]
            
            temp = dfs(crs, pre, set())
            
            if temp == -1:
                res[i] = True
            
        return res

