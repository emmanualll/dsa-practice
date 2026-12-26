# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root:
            return None
        
        if root == p or root == q:
            return root
        
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p , q)

        if left and right:
            return root
        
        return left or right

        # Lowest Common Ancestor of a Binary Tree – Recursive DFS:
# Find the lowest node that has both p and q as descendants.
# A node can also be its own ancestor.
#
# Base cases:
#   If root is None, return None (target not found).
#   If root == p or root == q, return root (target found).
#
# Recursively search both subtrees:
#   left = DFS(root.left)
#   right = DFS(root.right)
#
# Three possibilities:
#   1. If both left and right are non-None:
#      p and q are found on different sides.
#      Current root is the LCA.
#
#   2. If only one side returns a node:
#      Return that node using left or right.
#      Pass the found target/LCA upwards to the parent.
#
#   3. If both sides return None:
#      Return None (neither target was found).
#
# Time: O(n) | Space: O(h)
# n = number of nodes, h = height of the tree.