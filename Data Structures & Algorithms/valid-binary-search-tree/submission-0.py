# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def nodeValid( node, l, r):
            if not node:
                return True
            if not (l < node.val < r):
                return False

        
            return nodeValid(node.left,l, node.val) and nodeValid(node.right, node.val, r)
        l,r =  float('-infinity'), float('+infinity')
        return nodeValid(root, l,r)




        