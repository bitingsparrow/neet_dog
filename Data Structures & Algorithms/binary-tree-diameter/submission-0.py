# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.findPaths(root)
        return self.findLongestPath(root)

    def findPaths(self, root: [TreeNode]) -> int:
        if not root:
            return 0

        left_depth = self.findPaths(root.left) if root.left else 0
        right_depth = self.findPaths(root.right) if root.right else 0

        root.val = left_depth + right_depth
        return max(left_depth, right_depth) + 1

    def findLongestPath(self, root: [TreeNode]) -> int:
        if not root:
            return 0

        left_longest_depth = self.findLongestPath(root.left) if root.left else 0
        right_longest_depth = self.findLongestPath(root.right) if root.right else 0
        return max(left_longest_depth, right_longest_depth, root.val)
