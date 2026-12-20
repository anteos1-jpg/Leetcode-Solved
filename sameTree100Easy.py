# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pList, qList = [], []

        if p:
            pList.append(p)
        if q:
            qList.append(q)

        while pList and qList:
            pNode = pList.pop(0)
            qNode = qList.pop(0)

            if not pNode and not qNode:
                continue

            if (not pNode and qNode) or (pNode and not qNode):
                return False

            if pNode and qNode and pNode.val != qNode.val:
                return False

            pList.append(pNode.left if pNode else None)
            pList.append(pNode.right if pNode else None)
            qList.append(qNode.left if qNode else None)
            qList.append(qNode.right if qNode else None)

        return not pList and not qList