# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        q = deque()
        q.append((root, 0, 0))
        mpp = {}

        while q:
            node, v, level = q.popleft()

            if v not in mpp:
                mpp[v] = {}

            if level not in mpp[v]:
                mpp[v][level] = []

            mpp[v][level].append(node.val)

            if node.left is not None:
                q.append((node.left, v - 1, level + 1))

            if node.right is not None:
                q.append((node.right, v + 1, level + 1))

        ans = []

        for i in sorted(mpp.keys()):
            col = []
            for j in sorted(mpp[i].keys()):
                col.extend(sorted(mpp[i][j]))

            ans.append(col)

        return ans