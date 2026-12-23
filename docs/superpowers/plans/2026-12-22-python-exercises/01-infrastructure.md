# Stage 1: Python Infrastructure (Tasks 1–3)

Read `00-index.md` first. Its Global Constraints apply here.

---

### Task 1: `common/python/dsa_helpers.py` and helper tests

**Files:**
- Create: `common/python/dsa_helpers.py`
- Test: `common/python/test_dsa_helpers.py`
- Modify: `.gitignore` (append `__pycache__/`, `*.pyc` and `.pytest_cache/`)

**Interfaces:**
- Produces, used by every later task:
  - **Lists**
    - `class ListNode: __init__(self, val=0, next=None)`
    - `build_list(vals: list[int]) -> ListNode | None`
    - `build_list_with_cycle(vals: list[int], pos: int) -> ListNode | None`, where `pos = -1` means no cycle
    - `to_list(head, limit=1_000_000) -> list[int]`, which raises `RuntimeError("list exceeds node limit (cycle?)")` past `limit` nodes
    - `class RandomListNode: __init__(self, val)`, with fields `val`, `next`, `random`
    - `build_random_list(spec: list[tuple[int,int]])`
    - `to_random_spec(head, limit=1_000_000) -> list[tuple[int,int]]`, where `-1` = no random pointer and `-2` = a random pointer to a node outside the list
  - **Trees**
    - `class TreeNode: __init__(self, val=0, left=None, right=None)`
    - `build_tree(level_order: list[int | None]) -> TreeNode | None`
    - `to_level_order(root, limit=1_000_000) -> list[int | None]` (trailing `None`s trimmed; raises `RuntimeError` past the limit)
    - `find_node(root, val) -> TreeNode | None` (first match in BFS order)
    - `build_chain(n) -> TreeNode | None` (right-leaning chain with values `0..n-1`, built iteratively)
    - `build_balanced_bst(sorted_vals: list[int]) -> TreeNode | None` (built iteratively or with recursion depth ≤ log n)
  - **Graphs**
    - `edges_to_graph(n, edges, directed) -> list[list[int]]`
    - `weighted_edges_to_graph(n, edges, directed) -> list[list[tuple[int,int]]]`, from `{u,v,w}` edges to `(neighbor, weight)` pairs
  - **Random**
    - `rng() -> random.Random`, a single module-level instance seeded with `20261006`
    - `rand_int(lo, hi)` (inclusive)
    - `rand_list(n, lo, hi)`
    - `rand_string(n, lo='a', hi='z')`
  - **Timing**
    - `assert_fast(seconds: float)`, a `contextlib.contextmanager` that times its block with `time.perf_counter()` and calls `pytest.fail(f"took {t:.2f}s, limit {seconds}s (too slow for the target complexity)")` if it exceeds the limit

- [ ] **Step 1: Write `common/python/test_dsa_helpers.py`.** Port the 9 cases of `tests/common_test.cpp` to pytest, with the same values:
  - list round trip;
  - cyclic list raises `RuntimeError` with `limit=100`;
  - random-list round trip, with spec `[(7,-1),(13,0),(11,4),(10,2),(1,0)]`;
  - tree round trip `[3,9,20,None,None,15,7]`;
  - trailing `None`s trimmed;
  - cyclic tree raises;
  - `find_node`;
  - `build_chain(100000)` has depth 100000 (walk it iteratively);
  - `build_balanced_bst([1,2,3])` gives `[2,1,3]`;
  - graph helpers;
  - random utils stay in range.

  Add one test for `assert_fast`:
  ```python
  def test_assert_fast_fails_slow_block():
      with pytest.raises(pytest.fail.Exception):
          with assert_fast(0.01):
              time.sleep(0.05)
  ```

- [ ] **Step 2: Run it and see it fail.**
  ```bash
  PYTHONPATH=common/python python3 -P -m pytest -q --import-mode=importlib -p no:cacheprovider common/python/test_dsa_helpers.py
  ```
  Expected: `ModuleNotFoundError: No module named 'dsa_helpers'`.

- [ ] **Step 3: Implement `common/python/dsa_helpers.py`** with the interfaces above. Use iteration everywhere a list or tree can be long.

- [ ] **Step 4: Run Step 2 again.** Expected: all tests pass, and no `__pycache__` appears under `common/python` (check with `PYTHONDONTWRITEBYTECODE=1`, and confirm with `find common -name __pycache__`, which should print nothing).

- [ ] **Step 5: Append to `.gitignore`**, then commit:
  ```bash
  printf '__pycache__/\n*.pyc\n.pytest_cache/\n' >> .gitignore
  git add common/python .gitignore
  git commit -m "Add Python test helpers"
  ```

---

### Task 2: `./dsa` Python support, self-test, README

**Files:**
- Modify: `dsa`
- Modify: `tests/dsa_selftest.sh`
- Modify: `README.md` (add a "Solving in Python" section)

**Interfaces:**
- Consumes: `common/python/dsa_helpers.py` (Task 1).
- Produces:
  - **Commands**
    - `./dsa test <topic>[/<ex>] --py [--solution]`
    - `./dsa reset <topic>/<ex> --py`
    - `./dsa list [topic]` (two columns)
    - `./dsa verify [topic] [--starters] [--cpp|--py]`
  - **Environment variables**
    - `DSA_PYTHON` (default `python3`)
    - `DSA_PY_ARGS` (extra pytest arguments, appended)
  - **Status keys:** `t/ex:cpp` and `t/ex:py`. Legacy `t/ex` entries are read as C++.
  - **Python result words:** PASS, FAIL, TIMEOUT, BUILD-ERROR (pytest exit 2/4/5, e.g. a syntax error or no tests collected) and CRASH (any other non-zero exit).

**Behavior to implement in `dsa`** (bash 3.2; keep every existing C++ behavior byte-for-byte):

- **Language-aware paths.**
  - `py_stub_path t ex` → `topics/t/ex/ex.py`
  - `py_starter_path t ex` → `.starter/t/ex/ex.py`
  - `py_sol_path t ex` → `solutions/t/ex/ex.py`
  - `py_test_path t ex` → `topics/t/ex/test_ex.py`
  - `py_exercises_in t` lists the folders that contain `test_<name>.py`.
- **`run_one_py <topic> <ex> <ex|sol> <verbose>`.**
  - It runs the exact pytest command from the Global Constraints, wrapped in `run_timed`, with cwd = `$ROOT` and `PYTHONPATH` = the stub dir or the solution dir, plus `common/python`. It appends `$DSA_PY_ARGS`.
  - It maps exit codes: 0 PASS, 1 FAIL, 2/4/5 BUILD-ERROR, 142 TIMEOUT, other CRASH.
  - It prints the same result line format as `run_one`.
  - It records status under key `t/ex:py`, using the `.py` stub's checksum. Solution runs never record status.
- **Status.**
  - `record_status` and `lookup_status` take the full key.
  - C++ writes use `t/ex:cpp`.
  - C++ lookup tries `t/ex:cpp` first, then the legacy `t/ex`.
- **`cmd_test`.**
  - The `--py` flag selects `run_one_py`. It doesn't run `configure`, the CMake step, in Python mode.
  - If `$DSA_PYTHON -c 'import pytest'` fails, it calls `die "Python mode needs $DSA_PYTHON with pytest installed"`.
- **`normalize`.** A path to the `.py` stub or to `test_<ex>.py` normalizes to `t/ex`. This already works through the `*/*/*` rule; check that it does.
- **`cmd_list`.**
  - It prints a header line, `C++          Python       exercise`.
  - Each row shows the C++ state, then the Python state (`untouched` / `edited` / `passing` / `failing` / `timeout` / `build-error` / `crash`, or `-` if the exercise has no Python files), then `t/ex`.
- **`cmd_reset`.** `--py` resets `.py` from `.py` starter (backup to `.attempts/<t>_<ex>/<stamp>.py`) and leaves the C++ header untouched, and vice versa.
- **`cmd_verify`.**
  - Default: both languages. `--cpp` or `--py` limits it to one.
  - For Python, it runs each solution (or prints MISSING).
  - With `--starters`, it checks that the stub equals the starter (STARTER-DIFF), contains `TODO: implement` (NO-TODO), and produces FAIL (`STUB-<result>`).
  - When no topic is given, it also runs `common/python/test_dsa_helpers.py`, printing a `PASS  python_helpers` / `FAIL  python_helpers` line.
  - Python is skipped entirely, with an error, only if pytest is missing and `--py` was requested. A plain `verify` without pytest prints `MISSING python` and fails.
- **`usage`.** Document `--py`, `--cpp` and the env vars.

- [ ] **Step 1: Extend `tests/dsa_selftest.sh` first.**
  - Python fixtures go in the existing `topics/99_selftest` with C++ beside them. Each fixture folder gets `<name>.py` + `test_<name>.py` (+ `.starter` copy). The Python API is `def answer() -> int`, tested by `assert answer() == 42`.
  - Fixtures:
    - `ok` (stub returns 0, with a solution that returns 42);
    - `pysyntax` (stub `def answer( -> int:`);
    - `pyhang` (`while True: pass`).
  - Add these expectations:
    - `"py failing stub"`: `./dsa test 99/ok --py` → `^FAIL +99_selftest/ok$`
    - `"py solution switch"`: `./dsa test 99/ok --py --solution` → `^PASS +99_selftest/ok \(solution\)`
    - `"py syntax error"`: `./dsa test 99/pysyntax --py` → `^BUILD-ERROR` and the output contains `SyntaxError`
    - `"py hang killed"`: `DSA_RUN_TIMEOUT=3 ./dsa test 99/pyhang --py` → `^TIMEOUT`
    - `"py from another dir"`: `(cd / && $DSA test 99/ok --py)` → `^FAIL +99_selftest/ok$`
    - `"py path to stub"`: `./dsa test topics/99_selftest/ok/ok.py --py` → `^FAIL`
    - `"list shows both columns"`: `./dsa list 99` → `untouched +untouched +99_selftest/ok`
    - `"py reset"`: copy the solution `.py` over the stub, run the test (PASS), `./dsa reset 99/ok --py` → `Saved attempt`, then `./dsa test 99/ok --py` → `^FAIL`. The C++ `ok.hpp` stays unchanged (`cmp` against its starter).
    - `"no python cache dirs"`: `find "$ROOT/topics" "$ROOT/solutions" \( -name __pycache__ -o -name .pytest_cache \)` prints nothing
    - `"verify py flags missing"`: `./dsa verify 99 --py` → `^MISSING +99_selftest/pysyntax`
  - Update the existing `list` expectations to the two-column format.
  - Cleanup must remove the new fixtures too.

- [ ] **Step 2: Run the self-test.** `tests/dsa_selftest.sh`. Expected: the new Python checks FAIL, and the existing C++ checks still pass apart from the updated `list` format.

- [ ] **Step 3: Implement the `dsa` changes above.**

- [ ] **Step 4: Run the self-test again.** Expected: `dsa selftest: all passed`.

- [ ] **Step 5: Run the C++ regression check.** `./dsa verify --cpp`. Expected: `verify: OK` (169 PASS plus `common_tests`), the same as before this task. `./dsa list 02` still shows the learner's C++ states, read from the legacy keys.

- [ ] **Step 6: Update `README.md`.** Add a "Solving in Python" section:
  - every command takes `--py`;
  - the stub is `<name>.py` next to the `.hpp`;
  - progress in either language counts;
  - `./dsa list` shows both;
  - the overflow and sanitizer lessons are C++-only.

- [ ] **Step 7: Commit.**
  ```bash
  git add dsa tests/dsa_selftest.sh README.md
  git commit -m "Add Python mode to dsa"
  ```

---

### Task 3: Worked example `02_arrays_hashing/two_sum` (Python)

Every later exercise is modeled on these files.

**Files:**
- Create: `topics/02_arrays_hashing/two_sum/two_sum.py`, `test_two_sum.py`
- Create: `solutions/02_arrays_hashing/two_sum/two_sum.py`
- Create: `.starter/02_arrays_hashing/two_sum/two_sum.py`
- Modify: `topics/02_arrays_hashing/two_sum/PROBLEM.md` (add `## Python` before `## Hints`)

**Interfaces:**
- Consumes: `rand_int`, `rand_list` and `assert_fast` from `dsa_helpers`.
- Produces: `def twoSum(nums: list[int], target: int) -> list[int]`.

- [ ] **Step 1: Write `test_two_sum.py`,** porting the 4 `TEST_CASE`s of `test.cpp`:
  - `check_pair(nums, target)` asserts `len(got) == 2`, `0 <= i < j < len(nums)` and `nums[i] + nums[j] == target`.
  - `test_examples`: `([2,7,11,15], 9) → [0,1]`, `([3,2,4], 6) → [1,2]`, `([3,3], 6) → [0,1]`.
  - `test_edge_cases`: the five C++ subcases (minimum size, negatives with target 0, pair at the end, duplicates where only one copy is usable, extreme values ±10⁹), each through `check_pair`.
  - `test_randomized`: 300 trials as in C++.
  - `test_large_input`: the same construction as C++ (evens `0, 2, …` followed by `500_000_001, 500_000_003`, target `1_000_000_004`), with n = 200_000, expecting `[n-2, n-1]`. Only the call goes inside `with assert_fast(2.0):`.

- [ ] **Step 2: Write the stub and its starter copy.**
  ```python
  # Return [i, j] with i < j and nums[i] + nums[j] == target.
  # At least one valid pair exists; return any of them.
  def twoSum(nums: list[int], target: int) -> list[int]:
      # TODO: implement
      return []
  ```
  Copy it to `.starter/02_arrays_hashing/two_sum/two_sum.py`.

- [ ] **Step 3: Red.** `./dsa test 02/two_sum --py`. Expected: `FAIL`, with 4 failing tests.

  Note: the learner's C++ `two_sum.hpp` is already solved. Don't touch it.

- [ ] **Step 4: Write the solution** with the 4-line header. One pass with a dict from value to its earliest index.

- [ ] **Step 5: Green and timing.**
  - Run `DSA_PY_ARGS=--durations=0 ./dsa test 02/two_sum --py --solution`. Expected: `PASS … (solution)`, with `test_large_input` ≤ 0.5 s.
  - Brute force: paste the O(n²) pair scan into the stub, then run `DSA_RUN_TIMEOUT=20 ./dsa test 02/two_sum --py`. Expected: FAIL or TIMEOUT. Then `./dsa reset 02/two_sum --py`.

- [ ] **Step 6: Add the `## Python` section** to `PROBLEM.md`:
  ```markdown
  ## Python
  `def twoSum(nums: list[int], target: int) -> list[int]` in `two_sum.py` · Run: `./dsa test 02/two_sum --py`
  ```

- [ ] **Step 7: Verify and commit.**
  - Run `./dsa verify 02 --py --starters`. Expected: `two_sum` shows PASS (solution) and the stub check passes. The other 02 exercises show MISSING, which is expected until Task 4.
  - Run `git diff --stat` and check that it lists only the new `.py` files and `PROBLEM.md`.
  - Commit:
    ```bash
    git add topics/02_arrays_hashing/two_sum solutions/02_arrays_hashing/two_sum .starter/02_arrays_hashing/two_sum
    git commit -m "Add Python worked example: two_sum"
    ```
