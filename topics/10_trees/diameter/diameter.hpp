#pragma once
#include <tree_node.hpp>
#include <algorithm>


inline int height(TreeNode* root) {
    // returns the height at root
    if (root == NULL) {
        return 0;
    }

    return 1 + std::max(height(root->left), height(root->right));
}


inline int diameterAtNode(TreeNode* root) {
    return height(root->left) + height(root->right);
}


// Number of edges on the longest path between any two nodes. Single node or empty tree -> 0.
inline int diameterOfBinaryTree(TreeNode* root) {
    // TODO: implement
    if (root == NULL) {
        return 0;
    }
    if (root->left == NULL && root->right == NULL) {
        return 0;
    }
    if (root->left == NULL) {
        return std::max(diameterAtNode(root), diameterAtNode(root->right));
    }
    if (root->right == NULL) {
        return std::max(diameterAtNode(root), diameterAtNode(root->left));
    }
    
    return std::max(std::max(diameterAtNode(root), diameterAtNode(root->left)), diameterAtNode(root->right));

}
