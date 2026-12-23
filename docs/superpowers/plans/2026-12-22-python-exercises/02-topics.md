# Stage 2: Topics 02–22 and Final Check (Tasks 4–25)

Read `00-index.md` first. Every topic task follows the **Porting Procedure** (A–E) there.

Each task below gives:
- `TOPIC` and `NN`;
- its exercises, which means every folder under `topics/TOPIC/` that has a `test.cpp` (the C++ test is the source for all cases and values);
- **Python notes**: the only decisions that differ from a straight port.

Exercises not mentioned in the notes are straight ports.

**Never edit the learner's `.hpp` files.** Several exercises are already solved in C++. That doesn't change the Python work.

**Recursion-depth rule** (Review Focus 3):
- A `RecursionError` in a reference shows up as a failing test in the green step, so the green run is the check.
- In addition, every recursive reference must stay ≤ 800 deep on the largest test input. Estimate the depth from the input shape (tree height, recursion on n, and so on). If it could exceed 800, make the reference iterative.
- Only the tests listed as deliberate deep-recursion lessons may exceed the limit: `reverse_linked_list`, `tree_traversals`, the 300×300 grids in topic 12, and the Tarjan Large tests in topic 22.

---

### Task 4: Topic 02 Arrays and Hashing

`TOPIC=02_arrays_hashing`, `NN=02`. `two_sum` was done in Task 3; port the other 7.

Python notes:
- **`hash_map`.** API: `class HashMap: __init__(self, initial_buckets: int = 8)`, `put`, `get -> int | None`, `erase -> bool`, `size`, `bucketCount`.
  - Ban: no `dict`/`set` for storage. A list of buckets, each a Python list of `[key, value]` pairs, is the intended design. `hash()` is allowed.
  - Keep every bucket-count and load-factor assertion.
- **`longest_consecutive`.** Keep the `INT_MAX`/`INT_MIN` cases as value checks. Drop the "overflow crashes" wording from the Python note.
- Large inputs: reuse the C++ sizes where the reference stays ≤ 0.5 s; otherwise halve them until it does, re-checking that brute force still fails.

### Task 5: Topic 03 Two Pointers

`TOPIC=03_two_pointers`, `NN=03`.

Python notes:
- **`dedup_sorted`** (`removeDuplicates(nums: list[int]) -> int`) and **`partition_pivot`** (`partitionAround(nums: list[int], pivot: int) -> int`) mutate `nums` in place. The tests check the list afterwards, exactly as in C++.
- **`three_sum`** takes a list it may modify. The tests pass a copy (`threeSum(list(nums))`).
- **`trapping_rain_water`** has no Large test (C++ had none).

### Task 6: Topic 04 Sliding Window

`TOPIC=04_sliding_window`, `NN=04`.

Python notes:
- **`window_template`.** API:
  ```python
  def longestValidWindow(s: str, is_valid: Callable[[dict[str, int], int], bool]) -> int
  ```
  - The `freq` dict may contain zero-count keys. The predicates in the tests ignore them, as in C++.
  - Port the three predicate lambdas.
- **`longest_substring_no_repeat`:** printable ASCII as in C++. Keep the `"a b a!~ "` case.

### Task 7: Topic 05 Prefix Sums

`TOPIC=05_prefix_sums`, `NN=05`.

Python notes:
- **Classes:** `PrefixSum2D`, `NumArray` and `NumMatrix` keep their C++ method names (`sumRegion`, `sumRange`).
- **`prefix_sum_2d`:** drop the "needs long long" note. Keep the large-value case as a value check.

### Task 8: Topic 06 Stacks, Queues, Monotonic

`TOPIC=06_stacks_queues`, `NN=06`.

Python notes:
- **`queue_two_stacks`.**
  - `pop`/`peek` on an empty queue raise `IndexError`; tests use `pytest.raises(IndexError)`.
  - Ban: only two Python lists used as stacks (`append`/`pop`/`[-1]`), no `collections.deque`.
- **`min_stack`:** methods `push`, `pop`, `top`, `getMin`.
- **`eval_rpn`:** division truncates toward zero. Python `//` floors, which is a Python-specific trap. Keep the `6 / -132 → 0` case, and add `test_negative_division_truncates` with `["7","-2","/"] → -3` and a note in `PROBLEM.md`.

### Task 9: Topic 07 Binary Search

`TOPIC=07_binary_search`, `NN=07`.

Python notes:
- **`bounds`:** `lowerBound(a, x) -> int` and `upperBound(a, x) -> int`. Ban: no `bisect`. Compare against `bisect` inside the tests.
- **`koko_bananas`:** remove the int-overflow wording. The "huge piles" case stays as a value check.
- **`time_map`:** class `TimeMap` with `set` and `get`.

### Task 10: Topic 08 Linked Lists

`TOPIC=08_linked_lists`, `NN=08`. Import `ListNode` / `RandomListNode` and the builders from `dsa_helpers`.

Python notes:
- **`doubly_linked_list`.** Class `DoublyLinkedList` with its own node class, defined in the stub.
  - Empty `popFront`/`popBack`/`front`/`back` raise `IndexError`.
  - Ban: no `collections.deque`/`list` holding the elements.
  - Drop the destructor and double-free test, since that's C++-only.
- **`lru_cache`:** class `LRUCache`. Ban: no `collections.OrderedDict`. A dict plus your own doubly linked list is the intended design.
- **`reverse_linked_list`.** Keep the 10⁶-node Large test. A recursive solution raises `RecursionError`, which is the intended lesson; say so in the `## Python` note.
  - Shrink the list if building it plus the reference exceeds 0.5 s of timed work. Only the call is timed.
- **`merge_k_lists`:** `mergeKLists(lists: list[ListNode | None]) -> ListNode | None`. Recalibrate k so that one-at-a-time merging fails and the pairwise or heap reference passes.

### Task 11: Topic 09 Sorting and Selection

`TOPIC=09_sorting`, `NN=09`.

Python notes:
- **`sort_an_array`.**
  - `mergeSort`, `quickSort` and `heapSort` each take `a: list[int]`, sort in place and return `None`.
  - Ban: no `sorted`, `list.sort` or `heapq`.
  - Keep the sorted and all-equal quickSort Large inputs, recalibrated so a fixed-pivot Lomuto fails.
  - The quickSort reference must not recurse into the larger side (depth rule). Use a loop on the larger side or an explicit stack.
- **`quickselect` / `kth_largest_array`:** the "use quickselect" rule is honor-system, as in C++.

### Task 12: Topic 10 Trees and BSTs

`TOPIC=10_trees`, `NN=10`. Import `TreeNode` and the builders from `dsa_helpers`.

Python notes:
- **`tree_traversals`.** Keep the `build_chain(100000)` Large test. Recursive solutions raise `RecursionError`, which is the intended lesson.
- **`bst`:** class `BST` with its own nodes. Drop the destructor test. Ban: no `sortedcontainers` or other library structure.
- **`serialize_tree`:** `serialize(root) -> str` and `deserialize(data: str)`.
- **Depth rule.** Every reference except `tree_traversals` may recurse, because inputs stay balanced or are ≤ 800 deep. Apply the depth check from the top of this file.
  - The C++ `max_depth` test has a skewed 1000-node tree. In Python that exceeds the recursion limit, so shrink it to 700 nodes and say so in the note.

### Task 13: Topic 11 Heaps

`TOPIC=11_heaps`, `NN=11`.

Python notes:
- **`min_heap`.**
  - Class `MinHeap`: `__init__(self, values: list[int] | None = None)`, with heapify in O(n), plus `push`, `pop`, `top`, `size` and `empty`.
  - Empty `pop`/`top` raise `IndexError`.
  - Ban: no `heapq`.
- **Other exercises:** `heapq` is allowed and expected. Python's `heapq` is a min-heap, so the notes mention negation for max-heaps, the plan's original Python hint.

### Task 14: Topic 12 Graph Traversal and Topo Sort

`TOPIC=12_graphs`, `NN=12`.

Python notes:
- **`clone_graph`:** define `class GraphNode` (`val`, `neighbors`) in the stub *and* the solution, mirroring C++.
- **Grid inputs.**
  - Grids of `char` become `list[list[str]]`; grids of `int` become `list[list[int]]`; `graph_traversal`'s grids are `list[str]`.
  - Functions that take the grid by value in C++ receive a copy in the tests.
- **Depth.** References are iterative. The 300×300 grid Large tests stay. A recursive DFS raises `RecursionError` there, and the notes say so.

### Task 15: Topic 13 Union-Find

`TOPIC=13_union_find`, `NN=13`.

Python notes:
- **`union_find`.**
  - Class `UnionFind`: `find`, `unite`, `connected`, `componentCount`, `componentSize`.
  - The reference's `find` must be iterative, with no recursion, because chains of 10⁶ are possible.
  - Recalibrate the Large test, keeping both chain directions from the C++ test.

### Task 16: Topic 14 Shortest Paths and MSTs

`TOPIC=14_shortest_paths_mst`, `NN=14`.

Python notes:
- **`dijkstra`.**
  - `dijkstra(n, adj, src) -> list[float]`, with module constant `UNREACHABLE = math.inf` defined in the stub and the solution.
  - The tests import `UNREACHABLE` from the exercise module.
  - Drop the "exceeds INT_MAX" wording. Keep the large-weight case as a value check.
- **`kruskal`:** `kruskalMstWeight(n, edges: list[tuple[int,int,int]]) -> int`, returning `-1` if the graph is disconnected.

### Task 17: Topic 15 Backtracking

`TOPIC=15_backtracking`, `NN=15`. Straight ports. Recursion depth is ≤ n ≤ 20 everywhere.

### Task 18: Topic 16 Dynamic Programming

`TOPIC=16_dynamic_programming`, `NN=16`.

Python notes:
- **Memo depth (Review Focus 3).**
  - The `…Memo` entry points (`coinChangeMemo`, `lcsMemo`, `knapsackMemo`) recurse.
  - Python Large sizes for the memo variants must keep depth ≤ 800: `coinChangeMemo` amount ≤ 700 with coins `{1,2,5}`; `lcsMemo` |a| + |b| ≤ 700; `knapsackMemo` n ≤ 100.
  - The `…Tab` variants keep larger sizes.
  - `functools.cache` is allowed.
- **`decode_ways`, `distinct_subsequences`, `coin_change_ii`:** drop every overflow and `unsigned long long` note. Keep the expected values. The "trap" cases become plain value checks.
- **`word_break`, `lis`:** recalibrate the Large tests so that exponential (`word_break`) and O(n²) (`lis`) solutions fail.

### Task 19: Topic 17 Greedy and Intervals

`TOPIC=17_greedy_intervals`, `NN=17`.

Python notes:
- **`min_arrows`.** Drop the subtraction-comparator UBSan note. Keep the `INT_MIN`/`INT_MAX` cases as value checks.
- **Intervals** are `list[list[int]]`, matching LeetCode Python.

### Task 20: Topic 18 Bits and Math

`TOPIC=18_bits_math`, `NN=18`.

Python notes:
- **`hamming_weight`, `reverse_bits`:** take and return non-negative ints `< 2**32`.
- **`sum_two_integers`.** This is the Python-specific trap: Python ints are unbounded, so the carry loop never ends for negatives unless results are masked to 32 bits. Add `test_negative_inputs_terminate` with `(-1, 1) → 0` and `(-5, -7) → -12` inside `assert_fast(1.0)`, and explain the `0xFFFFFFFF` mask in the note.
- **`fast_pow`:** ban the built-in `pow(b, e, m)`; compare against it in the tests.
- **`pow_x_n`:** `n = INT_MIN` stays as a value check.
- **`sieve`, `count_primes`:** recalibrate the Large tests (a `bytearray` sieve is the reference). Trial division must still fail.

### Task 21: Topic 19 Tries

`TOPIC=19_tries`, `NN=19`.

Python notes:
- **`trie`:** class `Trie` with its own node class (dict or 26-slot list children, either allowed). Drop the destructor test.
- **`word_search_ii`:** recalibrate, keeping the skewed-letter board. The per-word DFS brute force must fail.

### Task 22: Topic 20 Range Queries

`TOPIC=20_range_queries`, `NN=20`.

Python notes:
- **`fenwick_tree`, `segment_tree`:** own arrays; no library structure.
- **`my_calendar_i`:** a sorted list with `bisect` is allowed and is a correct alternative. Keep the Large test such that the O(n²) scan fails, and check that a `bisect.insort` solution passes (`insort` is O(n) memmove but fast in practice; if it fails, shrink n and say so).

### Task 23: Topic 21 Strings

`TOPIC=21_strings`, `NN=21`.

Python notes:
- **`kmp`, `strstr_kmp`.** Ban: no `str.find`/`in`/`re` for the matching. Tests compare against `str.find` inside the test.
- **`rolling_hash`:** class `RollingHash`, with `hash(pos, len) -> int`. Keep the property tests (equal substrings → equal hashes; anagrams differ; distinct same-length substrings differ).
- **`longest_duplicate_substring`:** recalibrate. Binary search plus rolling hash must pass, and the O(n²) scan must fail.

### Task 24: Topic 22 Advanced Graphs

`TOPIC=22_advanced_graphs`, `NN=22`.

Python notes:
- **`tarjan_bridges_ap`, `critical_connections`.** The Python references must be **iterative** Tarjan (the depth rule; C++ allowed recursion). The C++ Large depth of ~10⁴ would raise `RecursionError` for a recursive Python solution. Keep it, and say so in the note.
- **`reconstruct_itinerary`:** recursion depth = number of tickets ≤ 300, so a recursive Hierholzer is fine.

### Task 25: Final verification

**Files:**
- Modify: every `topics/*/README.md`, one line only (the README hint below)

- [ ] **Step 1: README hint.**
  - In every topic README, insert this line immediately after the existing `Run everything: …` line, as its own line:
    ```
    Python: add `--py` to any command, e.g. `./dsa test NN/<exercise> --py`.
    ```
    Replace `NN` with the topic number.
  - Then confirm that no checkbox changed:
    ```bash
    for f in topics/*/README.md; do a=$(git show HEAD:$f | grep -c '^- \[x\]'); b=$(grep -c '^- \[x\]' $f); [ "$a" = "$b" ] || echo "MISMATCH $f"; done
    ```
    Expected: no output.
- [ ] **Step 2: Full verify.**
  - Run `rm -rf build && ./dsa verify`. Expected:
    - every C++ and Python solution PASS (338 lines);
    - `PASS common_tests` and `PASS python_helpers`;
    - no MISSING lines;
    - `verify: OK`.
  - Then run `./dsa verify --py --starters`. Expected: `verify: OK`, with no STARTER-DIFF, NO-TODO or STUB-* lines.
  - Don't run `--starters` for C++: the learner has already solved some C++ stubs, so they intentionally differ from `.starter/`.
- [ ] **Step 3: Cache check.**
  ```bash
  find topics solutions .starter \( -name __pycache__ -o -name .pytest_cache -o -name '*.pyc' \)
  ```
  Expected: no output.
- [ ] **Step 4: Inventory.**
  ```bash
  ls topics/*/*/test_*.py | wc -l
  ls solutions/*/*/*.py | wc -l
  ls .starter/*/*/*.py | wc -l
  grep -L '^## Python' topics/*/*/PROBLEM.md
  ```
  Expected: 169, 169 and 169; the `grep` prints nothing.
- [ ] **Step 5: Run the self-test.** `tests/dsa_selftest.sh`. Expected: `all passed`.
- [ ] **Step 6: Confirm the learner's files.** `git diff <base>..HEAD --stat -- 'topics/**/*.hpp' 'topics/**/test.cpp' '.starter/**/*.hpp' 'solutions/**/*.hpp'`. Expected: empty, where `<base>` is the commit before Task 1.
- [ ] **Step 7: Commit** the README lines and any fixes.
