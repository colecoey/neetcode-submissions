# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        sumPath = 0
        if root:
            rootVal = root.val

        def path(root):
            nonlocal sumPath, rootVal

            if not root:
                return False

            sumPath += root.val
            
            if not root.left and not root.right:
                if sumPath == targetSum:
                    return True
                else:
                    sumPath -= root.val
                    return False
            if path(root.left):
                return True
            if path(root.right):
                return True
            
            sumPath -= root.val
            return False

        return path(root)


