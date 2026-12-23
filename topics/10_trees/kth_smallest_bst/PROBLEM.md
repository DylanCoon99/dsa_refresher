# Kth Smallest Element in a BST
**Topic:** 10 Trees and Binary Search Trees · **Kind:** Practice · **Difficulty:** Medium
**Plan reference:** LeetCode "Kth Smallest Element in a BST" (title kept for cross-reference only)

## Problem
`root` is a valid binary search tree with distinct values. Return the `k`-th smallest value,
counting from `k = 1` for the smallest. `1 ≤ k ≤ n` always holds.

**Tree conventions:** trees are built with `build_tree` from level order, e.g. `{3, 9, 20, null, null, 15, 7}`; results are compared with `to_level_order`; the tests never free nodes. Large tree inputs here are balanced, so recursion is fine.

## Examples
- `{3, 1, 4, null, 2}`, `k = 1` → `1`
- `{5, 3, 6, 2, 4, null, null, 1}`, `k = 3` → `3`
- `{5, 3, 6, 2, 4, null, null, 1}`, `k = 6` → `6`

## Constraints
- 1 ≤ k ≤ n ≤ 1000 in the tests; values are distinct.
- Any `int` values.

## Target
Time: O(h + k) · Space: O(h) · Where: h = height of the tree.

## Python
`def kthSmallest(root: TreeNode | None, k: int) -> int` in `kth_smallest_bst.py` · Run: `./dsa test 10/kth_smallest_bst --py`
- `TreeNode` (fields `val`, `left`, `right`) comes from `dsa_helpers`; the stub already imports it. `None` replaces `nullptr`.
- The right-chain test has 450 nodes (k = 1, 225 and 450; C++ uses 1000 nodes) so a recursive solution stays under Python's recursion limit. These sizes leave room for about two Python frames per recursion level (a generator expression inside the recursive step, or a helper that calls back, adds frames per level and can exceed Python's limit of 1000), so keep the recursive step plain.

## Hints
<details><summary>Hint 1</summary>What order do the values come out in during an inorder traversal of a BST?</details>
<details><summary>Hint 2</summary>Do you need the whole traversal, or can you stop after the k-th node? An explicit stack makes stopping early easy.</details>
