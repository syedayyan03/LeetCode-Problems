# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p == None and q == None:
            return True

        if p == None or q == None:
            return False

        if p.val == q.val:
            if self.isSameTree(p.left, q.left) == False:
                return False

            if self.isSameTree(p.right, q.right) == False:
                return False

        elif p.val != q.val:
            return False

        return True
