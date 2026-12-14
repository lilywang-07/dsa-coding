# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        def dfs(node, largest):
            nonlocal count
            if node is None:
                return
            elif node.val >= largest:
                count += 1
            dfs(node.right, max(largest, node.val))
            dfs(node.left, max(largest, node.val))
            return

        dfs(root, root.val)
        return count