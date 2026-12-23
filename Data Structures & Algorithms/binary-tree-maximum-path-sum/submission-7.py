# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.abs_max = float("-inf")
        def dfs(root):
            if root is None:
                return None

            left = dfs(root.left)
            right = dfs(root.right)

            extendable = max(
                x for x in [
                    root.val,
                    root.val + (left or 0),
                    root.val + (right or 0), 
                ]
                if x is not None
            )
            complete = root.val + (left or 0) + (right or 0)
            
            self.abs_max = max(self.abs_max, complete, extendable)
            return extendable
        
        dfs(root)
        return self.abs_max