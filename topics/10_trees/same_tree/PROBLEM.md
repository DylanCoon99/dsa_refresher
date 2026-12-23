# Same Tree
**Topic:** 10 Trees and Binary Search Trees · **Kind:** Practice · **Difficulty:** Easy
**Plan reference:** LeetCode "Same Tree" (title kept for cross-reference only)

## Problem
Return `true` if the two trees have exactly the same shape and the same value at every
corresponding position, `false` otherwise. Two empty trees are the same; an empty tree and a
non-empty tree are not.

**Tree conventions:** trees are built with `build_tree` from level order, e.g. `{3, 9, 20, null, null, 15, 7}`; results are compared with `to_level_order`; the tests never free nodes. Large tree inputs here are balanced, so recursion is fine.

## Examples
- `{1, 2, 3}` and `{1, 2, 3}` → `true`
- `{1, 2}` and `{1, null, 2}` → `false` (same values, different shape)
- `nullptr` and `nullptr` → `true`

## Constraints
- 0 ≤ number of nodes ≤ 1000 in the tests, for each tree.
- Any `int` values.

## Target
Time: O(min(n, m)) · Space: O(h) · Where: n and m = the node counts of the two trees, h = height of the shorter tree.

## Python
`def isSameTree(p: TreeNode | None, q: TreeNode | None) -> bool` in `same_tree.py` · Run: `./dsa test 10/same_tree --py`
- `TreeNode` (fields `val`, `left`, `right`) comes from `dsa_helpers`; the stub already imports it. `None` replaces `nullptr`.
- The two chain tests use 450 and 449 nodes (C++ uses 1000 and 999) so recursion stays under Python's limit. These sizes leave room for about two Python frames per recursion level (a generator expression inside the recursive step, or a helper that calls back, adds frames per level and can exceed Python's limit of 1000), so keep the recursive step plain. Return a real `bool`; the tests compare with `is True` / `is False`.

## Hints
<details><summary>Hint 1</summary>When are two single positions "equal"? Consider the cases: both empty, exactly one empty, both present.</details>
<details><summary>Hint 2</summary>If both nodes are present and their values match, what else must be true about their children?</details>
