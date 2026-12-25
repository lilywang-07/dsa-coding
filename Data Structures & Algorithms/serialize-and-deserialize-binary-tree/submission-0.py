from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        result = ""
        q = deque([root])
        while q:
            for i in range(len(q)):
                node = q.popleft()
                if node is None:
                    result += "N,"
                    continue
                result += str(node.val) + ","
                q.append(node.left)
                q.append(node.right)
        print(result)
        return result
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        root = TreeNode(int(data[0])) if data[0] != "N" else None
        node = root
        q = deque([root])
        i = 1
        while q:
            node = q.popleft()
            if node is None:
                continue
            node.left = TreeNode(int(data[i])) if data[i] != "N" else None
            node.right = TreeNode(int(data[i+1])) if data[i+1] != "N" else None
            i += 2
            q.append(node.left)
            q.append(node.right)
        return root
