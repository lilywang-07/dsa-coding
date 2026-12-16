# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        nodes = {}
        for i, node in enumerate(inorder):
            nodes[node] = i
        counter = 0

        def build(left, right):
            nonlocal counter
            if left > right:
                return None
            mid = nodes[preorder[counter]]
            counter += 1
            root = TreeNode(inorder[mid])

            root.left = build(left, mid-1)
            root.right = build(mid+1, right)
            return root
            
        return build(0, len(inorder)-1)