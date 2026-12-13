# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root:
            return TreeNode(val)
        
        def insert(cur):
            if cur.val > val:
                if cur.left:
                    return insert(cur.left)
                else:
                    cur.left = TreeNode(val)
                    return root
            
            if cur.val < val:
                if cur.right:
                    return insert(cur.right)
                else:
                    cur.right = TreeNode(val)
                    return root   

        return insert(root) 

        