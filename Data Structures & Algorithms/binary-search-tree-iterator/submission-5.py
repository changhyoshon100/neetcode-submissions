# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.dummy = TreeNode(0)
        self.ptr = self.dummy
        self.hasnext = self.ptr
        def dfs(node):
            if not node:
                return None
            
            dfs(node.left)
            self.dummy.right = node
            self.dummy = self.dummy.right
            dfs(node.right)

        
        dfs(root)
        
        


    def next(self) -> int:
        if self.ptr.right:
            self.ptr = self.ptr.right
        return self.ptr.val

    def hasNext(self) -> bool:
        
        if self.ptr.right:
            return True
        return False

        


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()