"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        mp = defaultdict(list)

        def dfs(node):
            if node in mp:
                return mp[node]
            if not node:
                return None
            newNode = Node(node.val)
            mp[node] = newNode
            for nei in node.neighbors:
                mp[node].neighbors.append(dfs(nei))
            return mp[node]
        
        return dfs(node)