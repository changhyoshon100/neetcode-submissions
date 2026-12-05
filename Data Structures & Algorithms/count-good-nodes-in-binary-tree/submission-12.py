# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, nums):
            if not node:
                return 0
            add = 0
            if nums <= node.val:
                add = 1
                nums = node.val
            left = dfs(node.left, nums)
            right = dfs(node.right, nums)
            return left + right + add
            
        return dfs(root, root.val)