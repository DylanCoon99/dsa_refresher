# Python Alternatives for the DSA Exercises — Design

**Date:** 2026-12-22
**Builds on:** `docs/superpowers/specs/2026-10-06-dsa-cpp-exercises-design.md` (the C++ exercise repo)

## 1. Intent

The learner works through 169 C++ exercises (topics 02–22) and wants the **option to solve any of
them in Python** on days they don't feel like writing C++. Python is an alternative, not a second
curriculum: a problem solved in either language counts as done.

**Success looks like:** for any exercise, the learner can open a Python stub next to the C++ one,
run one command, and get the same quality of pass/fail feedback as in C++ — examples, edge cases,
randomized checks against brute force, and a large input that rejects the wrong complexity class.

## 2. Goals, non-goals, anti-goals

**Goals**
- A Python stub, a pytest test file and a hidden Python reference solution for **all 169**
  exercises, including ones already solved in C++.
- `./dsa` runs, lists, resets and verifies Python exactly as it does C++.
- One checklist per topic, unchanged: one box per problem, ticked when solved in either language.

**Non-goals**
- Translating the C++-specific lessons (integer overflow, sanitizer crashes, stack-depth CRASH
  from ASan) into Python. Python ints don't overflow; those tests are dropped in Python.
- A separate Python curriculum, Python-specific problems, or Python-only READMEs.
- Supporting Python versions other than the one installed (3.13 via Anaconda).

**Anti-goals** (would make this a failure even if it technically works)
- Any change that breaks or alters the C++ exercises, their stubs, `.starter/` copies, the
  learner's existing solutions, or their checked boxes.
- Python tests that a correct, idiomatic Python solution fails (e.g. large inputs sized for C++).
- `PROBLEM.md` drifting into two inconsistent problem statements.
- Python tests that silently test the reference solution instead of the learner's stub.

## 3. Constraints

- **No new dependencies.** pytest 8.3.4 is installed; `pytest-timeout` is **not** and must not be
  required.
- `./dsa` must stay compatible with macOS `/bin/bash` 3.2 (existing rule).
- Python interpreter: `python3` on PATH (`/Users/Dylan/anaconda3/bin/python3`, 3.13.5). `./dsa`
  should call `python3` (overridable with an env var, e.g. `DSA_PYTHON`).
- The learner has uncommitted/committed work in `topics/**/*.hpp`; nothing in this project may
  touch those files.

## 4. Approaches considered

| | Approach | Trade-off |
|---|---|---|
| **A (chosen)** | Python files **next to the C++ files** in each exercise folder (`two_sum.py`, `test_two_sum.py`); Python reference solutions in `solutions/NN_topic/<name>/<name>.py`; starters in `.starter/`. | Everything about a problem in one place; checklists and ⭐ picks unchanged. Cost: two more files per folder. |
| B | A separate `python/` tree mirroring `topics/`. | C++ folders untouched, but each problem lives in two places and `PROBLEM.md` must be duplicated or cross-linked, and will drift. |
| C | Python stubs only, no Python tests. | Much smaller, but loses pass/fail feedback — the core value. Ruled out. |

The learner picked **A**.

## 5. Decisions already made

| Decision | Choice | Who |
|---|---|---|
| Counting progress | Either language counts as done; one box per problem | Learner |
| Layout | Approach A | Learner |
| Function and class names | Same as C++ (`twoSum`, `LRUCache`), matching LeetCode's Python signatures | Claude (proposed, not objected to) |
| Test framework | pytest (installed) | Claude |
| Large inputs | Recalibrated for Python | Claude |
| Overflow-only tests | Dropped in Python | Claude |

## 6. Per-exercise files

For exercise `topics/NN_topic/<name>/`:

| File | Purpose |
|---|---|
| `<name>.py` | Learner-edited stub. Same API as the C++ stub, Python-style types (`list[int]`, `str`, `ListNode | None`), type-hinted. Each body has `# TODO: implement` and returns a neutral default (`[]`, `0`, `-1`, `False`, `None`, `""`). Classes have methods with `pass`/default returns. |
| `test_<name>.py` | pytest tests. Same case groups as the C++ test: examples, edge cases, randomized vs brute force, large input. |
| `solutions/NN_topic/<name>/<name>.py` | Reference solution with the same 4-line header comment as C++ (Approach / Key insight / Time+Space / Brute force), as `#` comments. |
| `.starter/NN_topic/<name>/<name>.py` | Pristine copy of the stub (for `./dsa reset`). |

**Naming:** the test file is `test_<name>.py`, not `test.py`, so pytest collects it and module names
never collide across exercises.

### 6.1 Selecting stub vs solution (the critical mechanism)

The test imports the exercise module by name: `from two_sum import twoSum`. Which file that resolves
to is decided **only** by `sys.path`, set by `./dsa`:

- learner run: `PYTHONPATH=<exercise dir>:<common/python>`
- solution run: `PYTHONPATH=<solutions/NN/name>:<common/python>`

pytest must be run with **`--import-mode=importlib`** so it does **not** prepend the test file's
directory to `sys.path` (otherwise the learner's `two_sum.py` would always shadow the solution —
the Python analogue of the angle-bracket-include rule). Also pass `-p no:cacheprovider` so no
`.pytest_cache/` appears in exercise folders, and run with `-B` / `PYTHONDONTWRITEBYTECODE=1` so no
`__pycache__/` appears either.

A Python reference solution must therefore pass `./dsa test NN/name --py --solution`, and the stub
must fail it — this proves the switch works.

### 6.2 Shared helpers: `common/python/dsa_helpers.py`

Python equivalents of `common/*.hpp`, same names and semantics:
- `ListNode(val=0, next=None)`, `build_list`, `build_list_with_cycle(vals, pos)`,
  `to_list(head, limit=1_000_000)` (raises on overrun, so cyclic output fails instead of hanging)
- `RandomListNode`, `build_random_list`, `to_random_spec` (−2 = random pointer outside the list)
- `TreeNode(val=0, left=None, right=None)`, `build_tree(level_order)` with `None` for gaps,
  `to_level_order(root, limit)` (trailing `None`s trimmed, raises on overrun), `find_node`,
  `build_chain(n)` (iterative), `build_balanced_bst(sorted_vals)`
- `edges_to_graph(n, edges, directed)`, `weighted_edges_to_graph(...)`
- `rng()` returning a module-level `random.Random(20261006)` (fixed seed), `rand_int`, `rand_list`,
  `rand_string`
- `assert_fast(seconds)`: a context manager that measures wall time with `time.perf_counter()` and
  fails the test (pytest `fail`) if the block exceeds the limit. This replaces doctest's
  `timeout(2.0)` since `pytest-timeout` isn't installed.

Plus `common/python/test_dsa_helpers.py` covering them (round trips, cycle guards).

### 6.3 Test rules (Python)

- Mirror every C++ example and edge case unless it only tests C++ integer overflow or
  sanitizer behavior. Values near `INT_MIN`/`INT_MAX` stay where they test logic (e.g. comparator
  traps, BST bounds) since the problems still promise 32-bit inputs.
- Brute force written inline, obviously correct.
- Any-order answers normalized or property-checked, as in C++.
- **Stubs must fail, never error.** Guard indexing/attribute access on results (e.g. `assert result
  is not None` before use) so a stub's default produces an assertion failure, not an exception that
  reads like a crash. (An exception in pytest is still a failure; the guard is for clearer
  messages.)
- **Large inputs:** wrapped in `with assert_fast(2.0):`. Sizes chosen so the Python reference runs
  in ≤ 0.5 s on this machine and the intended slow approach (from the solution's "Brute force"
  line) exceeds 2 s or is killed by `./dsa`'s run timeout. Expected values computed analytically or
  outside the timed block. Where Python can't separate the classes at a size where the reference
  stays fast, keep the test as a smoke test and say so in the `## Python` note.
- **Recursion depth:** Python's default limit is ~1000. Tests that deliberately use deep chains
  (`tree_traversals`, `reverse_linked_list`, …) keep doing so: a recursive solution raises
  `RecursionError`, which is the Python form of the C++ stack-overflow lesson. Elsewhere, large tree
  inputs stay balanced so recursion is fine, as in C++. Reference solutions must not raise the
  recursion limit.

### 6.4 `PROBLEM.md` changes

Append one `## Python` section (before `## Hints`) to each `PROBLEM.md`:

```markdown
## Python
`def twoSum(nums: list[int], target: int) -> list[int]` in `two_sum.py` · Run: `./dsa test 02/two_sum --py`
<notes only when behavior differs: dropped overflow lessons, recalibrated large-input size,
 RecursionError instead of CRASH, ListNode/TreeNode import line>
```

Nothing else in `PROBLEM.md` changes. Statements stay language-neutral; C++-only wording
(`long long`, `ListNode*`) stays in the C++ parts and is clarified in the Python note where it
would mislead.

### 6.5 READMEs

Topic READMEs are **unchanged** except: each exercise line's command can stay as is; add one line
near the top: "Python: add `--py` to any command, e.g. `./dsa test NN/<name> --py`." Checkboxes and
⭐ markers must not be modified. Root `README.md` gets a short "Solving in Python" section.

## 7. Tooling (`./dsa`)

| Command | Change |
|---|---|
| `./dsa test <topic>[/<ex>] [--py] [--solution]` | `--py` runs pytest instead of CMake. Topic runs print one line per exercise, as today. Result words: PASS, FAIL, TIMEOUT (run-timeout kill), and CRASH is not used for Python (an uncaught exception is FAIL). |
| `./dsa list [topic]` | Shows both languages per exercise, e.g. `passing    untouched   02_arrays_hashing/two_sum` with a header `C++  Python  exercise`. Status per language uses the existing checksum mechanism keyed `topic/ex:cpp` and `topic/ex:py`. |
| `./dsa reset <topic>/<ex> [--py]` | Resets the Python stub from `.starter/` (backup to `.attempts/`). Without `--py`, resets C++ as today. |
| `./dsa verify [topic] [--starters] [--cpp\|--py]` | Default verifies **both** languages: every C++ and Python solution passes; with `--starters`, every Python stub matches `.starter/`, contains `TODO: implement`, and FAILs. `common/python/test_dsa_helpers.py` runs with full verify, like `common_tests`. |

Python run command (conceptually):
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<dir>:<common/python> $DSA_PYTHON -m pytest -q --import-mode=importlib -p no:cacheprovider <test file>` wrapped in the existing perl run timeout. Exit code 0 → PASS, 1 → FAIL, 2–5 (pytest usage/collection errors) → FAIL with output shown (e.g. a syntax error in the stub reads like a C++ BUILD-ERROR; it may be reported as `BUILD-ERROR` for parity), 142 → TIMEOUT.

`tests/dsa_selftest.sh` gains Python fixtures: passing/failing stub, syntax error, infinite loop,
`--solution` switch actually loads the solution, reset restores the `.py` stub, `list` shows both
columns.

## 8. Verification (done when)

1. `./dsa verify --starters` → every C++ and Python solution PASS, every stub (both languages)
   FAIL, `verify: OK`.
2. Self-test passes, including the new Python cases.
3. No `.pyc`, `__pycache__/` or `.pytest_cache/` anywhere under `topics/` or `solutions/` after a full
   run (`.gitignore` also covers them as a backstop).
4. The learner's C++ files and checkboxes are byte-identical to before (git diff shows no changes to
   `topics/**/*.hpp`, `test.cpp`, `.starter/**/*.hpp`, or checkbox states).
5. Each Large Python test: reference ≤ 0.5 s; brute force fails.

## 9. Calls made after review (Claude's, correctable)

1. **Library bans in Implement items: same honor system as C++.** Each Python stub/PROBLEM note
   names the Python equivalent that is off-limits (`hash_map`: no `dict`/`set` for storage, built-in
   `hash()` allowed; `min_heap`: no `heapq`; `bounds`: no `bisect`; `sort_an_array`/`quickselect`:
   no `sorted`/`list.sort`/`heapq`; `queue_two_stacks`: only two `list`s used as stacks, no
   `collections.deque`; `doubly_linked_list`, `bst`, `trie`, `fenwick_tree`, `segment_tree`: own
   nodes/arrays, no library structure doing the work). Tests check behavior only, exactly as the C++
   tests do (e.g. `bucketCount()` growth); no monkeypatching or cheat detection.
2. **Tests are faithful ports of `test.cpp`.** Same cases and expected values. Allowed differences:
   drop overflow/sanitizer-only cases; recalibrate large inputs; add a case only where Python
   semantics create a new trap (e.g. `RecursionError` on deep chains) and note it. Each Python test
   must still pass against the C++-verified reference behavior.
3. **pytest invocation:** run from the **repo root** with explicit `--rootdir=<repo root>`, no
   `pytest.ini`, no `conftest.py`, and `-P` (Python 3.11+ "safe path") so `python -m` does not put the
   cwd on `sys.path`; `--import-mode=importlib` as in §6.1. `PYTHONPATH` alone selects stub vs
   solution.
4. **Existing status file:** entries without a language suffix are read as C++ (backward
   compatible); new writes use `:cpp` / `:py`. No migration step, no lost history.
5. **API mapping:** `std::optional<T>` → `T | None`; `size_t`/`int` → `int`; in-place
   `std::vector&` mutation → mutate the given `list` in place and return the same value the C++
   function returns; `window_template`'s predicate → a `Callable[[dict[str, int], int], bool]` with
   the same monotonicity contract; `GraphNode` (clone_graph) is defined in the exercise's own
   `.py` stub and solution, mirroring C++; `ListNode`/`TreeNode`/`RandomListNode` come from
   `dsa_helpers`. Methods returning `void` in C++ return `None`.
6. **Missing tools:** if `python3` or pytest is unavailable, `--py` commands and `verify` (which
   includes Python by default) stop with a clear error; `verify --cpp` still works without Python.

## 10. Left to the builder

- Exact Python type hints and `ListNode | None` style; whether design-problem classes use
  `__init__` exactly as LeetCode does (they should).
- Calibrated large-input sizes per exercise, within the rules in §6.3.
- How to batch the 169 exercises into tasks (by topic, as the C++ build did, is expected).
- Wording of the `## Python` notes.
