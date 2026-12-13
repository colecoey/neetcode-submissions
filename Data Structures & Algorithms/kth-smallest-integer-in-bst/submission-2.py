# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # I think we want in order for smallest

        # we could do inorder dfs and have a global array that dfs appends to

        # Then we could access the k-th index maybe + 1 since they are doing 1 indexed
        if not root:
            return 

        count = 0
        res = 0

        def dfs(root):
            nonlocal count, res
            if not root or count >= k:
                return
            
            dfs(root.left)
            if count == k:
                return
            count += 1
            if count == k:
                res = root.val
            dfs(root.right)
                
        dfs(root)
        return res
