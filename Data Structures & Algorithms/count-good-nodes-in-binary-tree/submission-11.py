# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(curr, par):
            if not curr:
                return 0
            add = 0
            if curr.val >= par:
                add = 1
                par = curr.val

            left = dfs(curr.left, par)
            right = dfs(curr.right, par)
            return left + right + add
        return dfs(root, float('-inf'))