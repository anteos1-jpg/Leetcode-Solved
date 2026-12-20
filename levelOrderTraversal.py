# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        # The final result list
        result = []

        def traverse(node, level):
            if not node:
                return
            
            # If this level hasn't been encountered before
            if level == len(result):
                result.append([])

            # Append current node's value to its corresponding level
            result[level].append(node.val)

            # Recursive calls for left and right children
            traverse(node.left, level+1)
            traverse(node.right, level+1)

        # Start traversal with root at level 0
        traverse(root, 0)
        return result
    
