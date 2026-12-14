# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # maps values to their indices in inorder list
        indices = {val: idx for idx, val in enumerate(inorder)}
        # track where we are in preorder since we build the tree in preorder with the extra info
        # that inorder gives us for the left and right child
        self.pre_idx = 0

        def dfs(l, r):
            # pointers representing left and right portions of the inorder array everything to the left
            # of a given index in inorder is a left subtree and right vice versa
            if l > r:
                return None
            # get the next value from preorder and advance the ptr and create the node
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)

            # find the index in inorder matching the value from pre order to split left and right
            mid = indices[root_val]
            # recurse call dfs to build and connect left subtrees
            root.left = dfs(l, mid - 1)
            # recurse call dfs to build and connect right subtrees
            root.right = dfs(mid + 1, r)
            
            return root

        return dfs(0, len(inorder) - 1)

