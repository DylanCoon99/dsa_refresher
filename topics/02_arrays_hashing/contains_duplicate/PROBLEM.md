# Contains Duplicate
**Topic:** 02 Arrays and Hashing · **Kind:** Practice · **Difficulty:** Easy
**Plan reference:** LeetCode "Contains Duplicate" (title kept for cross-reference only)

## Problem
Given a list of integers `nums`, return `true` if some value appears at least twice, and
`false` if every value is distinct.

## Examples
- `nums = {1, 2, 3, 1}` → `true` (1 appears twice)
- `nums = {1, 2, 3, 4}` → `false`
- `nums = {7}` → `false` (a single element cannot repeat)

## Constraints
- 1 ≤ n ≤ 10⁵
- Values fit in `int`.

## Target
Time: O(n) · Space: O(n)

## Python
`def containsDuplicate(nums: list[int]) -> bool` in `contains_duplicate.py` · Run: `./dsa test 02/contains_duplicate --py`
- Value checks use `-2**31` and `2**31 - 1` for the `INT_MIN`/`INT_MAX` cases.
- The Large test uses 10^5 distinct values, as in C++.

## Hints
<details><summary>Hint 1</summary>While scanning left to right, what do you need to remember about the elements already passed?</details>
<details><summary>Hint 2</summary>Can a set tell you in O(1) whether the current value has been seen before?</details>
