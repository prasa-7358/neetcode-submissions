# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorderIndex={}
        for i in range(len(inorder)):
            inorderIndex[inorder[i]]=i
        preorderIndex=0
        def build(left,right):
            nonlocal preorderIndex
            if left>right:
                return None
            rootvalue=preorder[preorderIndex]
            preorderIndex=preorderIndex+1
            root=TreeNode(rootvalue)
            rootposition=inorderIndex[rootvalue]
            root.left=build(left,rootposition-1)
            root.right=build(rootposition+1,right)
            return root
        return build(0,len(inorder)-1)