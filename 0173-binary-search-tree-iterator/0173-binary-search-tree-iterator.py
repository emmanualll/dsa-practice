# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.stack = []
        while root:
            self.stack.append(root)
            root = root.left

    def next(self) -> int:
        res = self.stack.pop()
        cur = res.right
        while cur:
            self.stack.append(cur)
            cur = cur.left
        return res.val

    def hasNext(self) -> bool:
        return self.stack != []


# BST Iterator – Iterative Inorder Traversal:
# Inorder traversal of a BST gives values in sorted (ascending) order.
# Initially, push all left nodes from the root onto the stack.
# next(): Pop the top node (smallest remaining value) and return it.
# If the popped node has a right child, push that child and all its left descendants.
# hasNext(): Check whether the stack is non-empty.
# The stack stores nodes yet to be processed.
# Time: O(1) average per next() | Space: O(h), h = tree height.