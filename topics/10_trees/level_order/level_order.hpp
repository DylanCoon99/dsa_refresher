#pragma once
#include <tree_node.hpp>
#include <vector>
#include <queue>

// Values grouped by depth, left to right. Empty tree -> {} (no rows).
inline std::vector<std::vector<int>> levelOrder(TreeNode* root) {
    // TODO: implement

    if (root == NULL) {
        return {};
    }

    std::vector<std::vector<int>> result;
    std::queue<TreeNode*> queue;
    int level_size;

    std::vector<int> current_level;

    queue.push(root);

    while (queue.size() != 0) {
        level_size = static_cast<int>(queue.size());

        current_level = {};

        for (int i = 0; i < level_size; ++i) {
            TreeNode* node = queue.front();
            queue.pop();
            current_level.push_back(node->val);

            if (node->left) {
                queue.push(node->left);
            }
            if (node->right) {
                queue.push(node->right);
            }

        }

        result.push_back(current_level);

    }
    return result;


}
