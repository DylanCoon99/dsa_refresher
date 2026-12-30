# 04 · Sliding Window
Run everything: `./dsa test 04` · Status: `./dsa list 04`
Python: add `--py` to any command, e.g. `./dsa test 04/<exercise> --py`.

## Diagnostic
Attempt cold (≤ 40 min each): `longest_substring_no_repeat`, `char_replacement`. Both comfortable → skim Review, do Implement, go to Mastery.

## Review (from memory first)
- [ ] Fixed-size windows.
- [ ] Variable-size windows: expand on the right, contract on the left while a constraint is violated.
- [ ] Maintaining window state with counters, hash maps, or a deque.

## Implement
- [ ] `window_template`: a reusable variable-window template that maintains a frequency map · `./dsa test 04/window_template`

## Practice
⭐ = interview priority: do these first if you're short on time.
- [x] `best_time_stock` · Easy · `./dsa test 04/best_time_stock`
- [x] `longest_substring_no_repeat` · Medium · `./dsa test 04/longest_substring_no_repeat` · ⭐ interview priority
- [x] `char_replacement` · Medium · `./dsa test 04/char_replacement` · ⭐ interview priority
- [ ] `permutation_in_string` · Medium · `./dsa test 04/permutation_in_string`
- [ ] `min_window_substring` · Hard · `./dsa test 04/min_window_substring` · ⭐ interview priority
- [ ] `sliding_window_max` · Hard · `./dsa test 04/sliding_window_max`

## By language
The checklists above count a problem as done in either language. These track each language separately.

### C++
- [ ] `window_template` · `./dsa test 04/window_template`
- [x] `best_time_stock` · `./dsa test 04/best_time_stock`
- [x] `longest_substring_no_repeat` · `./dsa test 04/longest_substring_no_repeat`
- [x] `char_replacement` · `./dsa test 04/char_replacement`
- [ ] `permutation_in_string` · `./dsa test 04/permutation_in_string`
- [ ] `min_window_substring` · `./dsa test 04/min_window_substring`
- [ ] `sliding_window_max` · `./dsa test 04/sliding_window_max`

### Python
- [ ] `window_template` · `./dsa test 04/window_template --py`
- [ ] `best_time_stock` · `./dsa test 04/best_time_stock --py`
- [ ] `longest_substring_no_repeat` · `./dsa test 04/longest_substring_no_repeat --py`
- [ ] `char_replacement` · `./dsa test 04/char_replacement --py`
- [ ] `permutation_in_string` · `./dsa test 04/permutation_in_string --py`
- [ ] `min_window_substring` · `./dsa test 04/min_window_substring --py`
- [ ] `sliding_window_max` · `./dsa test 04/sliding_window_max --py`

## CLRS quick reference
Not directly covered by CLRS.

## Mastery criteria
- [ ] Any "longest/shortest contiguous subarray or substring satisfying a condition" problem can be solved in O(n) using the template.
