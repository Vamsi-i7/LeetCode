# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        res = []

        def inorder(node):
            if not node: return

            inorder(node.left)
            res.append(node.val)
            inorder(node.right)
        inorder(root)



        for i in range(len(res)):
            for j in range(i + 1, len(res)):
                if res[i] + res[j] == k:
                    return True
        return False
        