/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    int maxDepth(TreeNode* root) {
        if(root==NULL){
          return 0;
        }
        int leftMaxDepth = maxDepth(root->left);
        leftMaxDepth+=1;
        int rightMaxDepth = maxDepth(root->right);
        rightMaxDepth+=1;
        if(leftMaxDepth>rightMaxDepth){
          return leftMaxDepth;
        }else{
          return rightMaxDepth;
        }
    }
};

//we're returning an int
//check if tree is empty
//recursively keep going right and left
//return the larger value