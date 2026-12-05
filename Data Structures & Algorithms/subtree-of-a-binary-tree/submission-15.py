# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(node, subNode):
            
            if not node and not subNode:
                return True
            if not node or not subNode:
                return False
            if node.val != subNode.val:
                return False

            a = sameTree(node.left, subNode.left)  
            b = sameTree(node.right, subNode.right)
            return a and b
        
        def dfs(node):
            if not node:
                return False
            if sameTree(node, subRoot):
                return True
            

            return dfs(node.left) or dfs(node.right)
        
        return dfs(root)

            