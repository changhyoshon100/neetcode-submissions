# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        res = []
        total = 0
        def dfs(node, ch):
            if not node:
                return 0
            digit = str(node.val)
            ch += digit
            if not node.left and not node.right:
                res.append(ch)
                return 0

            dfs(node.left, ch)
            dfs(node.right, ch)
            
        dfs(root, "")
        for r in res:
            total += int(r)
        return total