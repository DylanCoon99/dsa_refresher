# 03 · Two Pointers
Run everything: `./dsa test 03` · Status: `./dsa list 03`
Python: add `--py` to any command, e.g. `./dsa test 03/<exercise> --py`.

## Diagnostic
Attempt cold (≤ 40 min each): `three_sum`, `container_most_water`. Both comfortable → skim Review, do Implement, go to Mastery.

## Review (from memory first)
- [x] Opposite-direction pointers on sorted data.
- [x] Same-direction (read/write) pointers for in-place modification.
- [x] Fast and slow pointers. Their use for cycles is revisited in Linked Lists.

## Implement
- [x] `dedup_sorted`: in-place deduplication of a sorted array · `./dsa test 03/dedup_sorted`
- [x] `partition_pivot`: partition an array around a pivot in place · `./dsa test 03/partition_pivot`

## Practice
⭐ = interview priority: do these first if you're short on time.
- [x] `valid_palindrome` · Easy · `./dsa test 03/valid_palindrome`
- [x] `two_sum_ii` · Medium · `./dsa test 03/two_sum_ii`
- [x] `three_sum` · Medium · `./dsa test 03/three_sum` · ⭐ interview priority
- [x] `container_most_water` · Medium · `./dsa test 03/container_most_water` · ⭐ interview priority
- [x] `trapping_rain_water` · Hard · `./dsa test 03/trapping_rain_water` · ⭐ interview priority

## By language
The checklists above count a problem as done in either language. These track each language separately.

### C++
- [x] `dedup_sorted` · `./dsa test 03/dedup_sorted`
- [x] `partition_pivot` · `./dsa test 03/partition_pivot`
- [x] `valid_palindrome` · `./dsa test 03/valid_palindrome`
- [x] `two_sum_ii` · `./dsa test 03/two_sum_ii`
- [x] `three_sum` · `./dsa test 03/three_sum`
- [x] `container_most_water` · `./dsa test 03/container_most_water`
- [x] `trapping_rain_water` · `./dsa test 03/trapping_rain_water`

### Python
- [ ] `dedup_sorted` · `./dsa test 03/dedup_sorted --py`
- [ ] `partition_pivot` · `./dsa test 03/partition_pivot --py`
- [ ] `valid_palindrome` · `./dsa test 03/valid_palindrome --py`
- [ ] `two_sum_ii` · `./dsa test 03/two_sum_ii --py`
- [ ] `three_sum` · `./dsa test 03/three_sum --py`
- [ ] `container_most_water` · `./dsa test 03/container_most_water --py`
- [ ] `trapping_rain_water` · `./dsa test 03/trapping_rain_water --py`

## CLRS quick reference
Not directly covered by CLRS.

## Mastery criteria
- [x] It can be recognized immediately when sorted input permits a two-pointer approach, and the reason each pointer moves can be justified.
