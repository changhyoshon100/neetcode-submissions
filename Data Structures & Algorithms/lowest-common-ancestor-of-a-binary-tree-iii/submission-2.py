"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        def dfs(node):
            if not node:
                return None

            if p.val == node.val or q.val == node.val:
                print(node.val)
                return node
            
            left = dfs(node.left)
            right = dfs(node.right)

            if left and right:
                return node 
            if left or right:
                res = left if left else right
                return res
            
            
            
        return dfs(root)
        