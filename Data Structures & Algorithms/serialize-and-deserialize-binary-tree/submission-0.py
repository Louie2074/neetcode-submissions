# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        def dfs(root):
            if not root:
                return ["#"]
            left = dfs(root.left)
            right = dfs(root.right)

            return [str(root.val)] + left + right
    
        return ",".join(dfs(root))
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        values = data.split(",")
        self.idx = 0
        def dfs():
            val = values[self.idx]
            self.idx+=1

            if val == "#":
                return None

            root = TreeNode(int(val))
            root.left = dfs()
            root.right = dfs()

            return root
        return dfs()