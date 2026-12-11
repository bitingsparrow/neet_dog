# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.getBalanceStats(root)
        return self.reportBalance(root)

    def reportBalance(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        if root.val > 1:
             return False

        return self.reportBalance(root.left) and self.reportBalance(root.right)

    def getBalanceStats(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        height_left = self.getBalanceStats(root.left)
        height_right = self.getBalanceStats(root.right)
        
        highest = height_left if height_left > height_right else height_right
        highest += 1

        root.val = abs(height_left - height_right)
        return highest
