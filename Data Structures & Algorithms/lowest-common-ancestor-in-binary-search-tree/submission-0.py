# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        return self.findAncestorsAndDescendants(root, p, q).get("lowestCommonAncestor")

    def findAncestorsAndDescendants(self, root: TreeNode,
                                    p: TreeNode, q: TreeNode,
                                    p_a: TreeNode = None, q_a: TreeNode = None,
                                    p_d: TreeNode = None, q_d: TreeNode = None) -> dict[str, TreeNode]:
        if root is None:
            return {}

        if root == q:
            if p_a:
                return {"lowestCommonAncestor": p_a}
            q_a = root
            q_d = root

        if root == p:
            if q_a:
                return {"lowestCommonAncestor": q_a}
            p_a = root
            p_d = root

        found = self.findAncestorsAndDescendants(root.left, p, q, p_a, q_a, p_d, q_d)
        if found.get("lowestCommonAncestor"):
            return found
        if found.get("q_d", None):
            if q_d is None:
                q_a = root
                q_d = root
        if found.get("p_d", None):
            if p_d is None:
                p_a = root
                p_d = root

        found = self.findAncestorsAndDescendants(root.right, p, q, p_a, q_a, p_d, q_d)
        if found.get("lowestCommonAncestor"):
            return found
        if found.get("q_d", None):
            if q_d is None:
                q_d = root
        if found.get("p_d", None):
            if p_d is None:
                p_d = root

        return {"lowestCommonAncestor": None, "q_d": q_d, "p_d": p_d}
