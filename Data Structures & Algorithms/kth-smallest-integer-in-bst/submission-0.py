# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(node):
            if node is None:
                return []
            right = dfs(node.right)
            left = dfs(node.left)

            return left + [node] + right
        
        order = dfs(root)
        return order[k-1].val