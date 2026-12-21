# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        res = 0
        def dfs(node, i):
            nonlocal res
            
            if not node:
                return 0
            if not node.left and not node.right:
                i += str(node.val)
                res += int(i)
                return 0
            

            dfs(node.left, i + str(node.val))
            dfs(node.right, i + str(node.val))
        
        dfs(root, "")
        return res