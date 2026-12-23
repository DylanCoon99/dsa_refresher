# Python Exercise Alternatives — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give all 169 exercises a Python stub, pytest tests and a reference solution, runnable through `./dsa ... --py`, without touching any C++ file or checkbox.

**Architecture:**
- Python files sit next to the C++ files in each exercise folder.
- A shared helper module, `common/python/dsa_helpers.py`, provides the list, tree, graph, random and timing helpers.
- `./dsa` runs pytest with `PYTHONPATH` pointing at either the exercise folder or the solution folder, so the same test file checks the stub or the reference solution.

**Tech Stack:** Python 3.13.5 (Anaconda `python3`), pytest 8.3.4 (installed), bash 3.2, perl (for the run timeout).

**Spec:** `docs/superpowers/specs/2026-12-22-python-exercises-design.md`. Read §6–§9; §9 lists the calls made after review.

## Plan files (chunked per CLAUDE.md)

| File | Contents | Tasks |
|---|---|---|
| `00-index.md` | Constraints, review focus, porting procedure, master checklist | — |
| `01-infrastructure.md` | Helpers, `./dsa --py`, self-test, README, worked example `two_sum` | 1–3 |
| `02-topics.md` | Topics 02–22 (per-topic Python notes) and the final check | 4–25 |

## Global Constraints

**Do not touch**
- Never modify `topics/**/*.hpp`, `topics/**/test.cpp`, `.starter/**/*.hpp`, `solutions/**/*.hpp`, or any `- [ ]` / `- [x]` checkbox state.
- The learner's work lives in those files. Verify with `git diff --stat` before every commit.

**Names and contracts**
- Function and class names are identical to the C++ stub (`twoSum`, `LRUCache`, `mergeSort`, …).
- Python file names are `<name>.py` (stub) and `test_<name>.py` (tests).
- Solutions go at `solutions/NN_topic/<name>/<name>.py`; starters at `.starter/NN_topic/<name>/<name>.py`.
- API mapping (spec §9.5):
  - `std::optional<T>` → `T | None`; `size_t` → `int`; `void` → `None`.
  - `std::vector&` mutation → mutate the given `list` in place and return what C++ returns.
  - C++ `std::out_of_range` → raise `IndexError`.
  - `ListNode`, `TreeNode` and `RandomListNode` come from `dsa_helpers`. `GraphNode` is defined in the exercise's own `.py`.

**Stubs**
- Every function or method body has `# TODO: implement` and returns a neutral default.
- Every stub must produce FAIL, never PASS, against its tests.

**Tests and solutions**
- Tests are faithful ports of `test.cpp` (spec §9.2), with three allowed differences:
  - drop overflow- or sanitizer-only cases;
  - recalibrate large inputs;
  - add a Python-specific trap case only when noted.
- Large inputs go inside `with assert_fast(2.0):`. The reference must take ≤ 0.5 s on this machine, and the solution's "Brute force" approach must fail the test (or hit TIMEOUT).
- Reference solutions never call `sys.setrecursionlimit`. Recursion depth in any reference run stays ≤ 800 (the default limit is 1000).
- Library bans are honor-system notes, listed per topic in `02-topics.md`. They are never enforced by tests.

**pytest command (exact)**
- Run from the repo root:
  ```
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<dir>:$ROOT/common/python $DSA_PYTHON -P -m pytest -q --rootdir="$ROOT" --import-mode=importlib -p no:cacheprovider <test file>
  ```
- `DSA_PYTHON` defaults to `python3`.
- Do not create `pytest.ini`, `conftest.py` or any `__init__.py` under `topics/` or `solutions/`.

**Commits**
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Review Focus

These are the five failure modes the spec implies but no exercise test covers, most likely first. Each has a pinned test in the task named in brackets.

1. **`--solution` silently loads the learner's stub.** The solution run must import from `solutions/`. [Task 2: self-test "py solution switch"]
2. **Stray `__pycache__/` or `.pytest_cache/` folders appear in `topics/` or `solutions/` after runs.** [Task 2: self-test "no python cache dirs"; Task 25 step 3]
3. **A correct recursive or memoized Python solution raises `RecursionError` on an ordinary, non-deep test.** Only the deliberately deep tests may do this. [Tasks 13, 19, 25: depth rule in their notes, plus a reference-run check]
4. **Running `./dsa test NN/ex --py` from another directory, or with a tab-completed `.py` path.** It should still work. [Task 2: self-test "py from another dir", "py path to stub"]
5. **A syntax error in the learner's `.py` should read like a build error**, showing the traceback and BUILD-ERROR, not a confusing FAIL. [Task 2: self-test "py syntax error"]

---

## Porting Procedure (every topic task follows it)

Inputs for each exercise `topics/NN_topic/<name>/`:
- `PROBLEM.md`
- the C++ stub `<name>.hpp`, for the signature
- `test.cpp`, the source of truth for test cases
- `solutions/NN_topic/<name>/<name>.hpp`, for the reference algorithm

**A. Stub `<name>.py`**
- `from __future__ import annotations` is unnecessary on 3.13. Import `ListNode`/`TreeNode` from `dsa_helpers` when needed.
- Include the same contract comment as the C++ stub, with type hints.
- Every body is `# TODO: implement`, then a default return.

**B. Tests `test_<name>.py`**
- `from <name> import <api>` and `from dsa_helpers import ...`.
- One `def test_...` per C++ `TEST_CASE`. Turn SUBCASEs into separate tests or parametrized cases.
- Assert before indexing into results, so a stub's default gives an assertion message.
- Large tests go inside `with assert_fast(2.0):` around only the call under test. Inputs and expected values are built outside the timed block.

**C. Solution `solutions/.../<name>.py`**
- Header comment, four `#` lines:
  ```
  # Approach: <1–2 sentences>
  # Key insight: <one sentence>
  # Time: O(...)  Space: O(...)
  # Brute force: <naive approach and complexity>
  ```
- Port the C++ reference's algorithm idiomatically.

**D. `PROBLEM.md`**
- Insert a `## Python` section immediately before `## Hints`:
  ```markdown
  ## Python
  `def twoSum(nums: list[int], target: int) -> list[int]` in `two_sum.py` · Run: `./dsa test 02/two_sum --py`
  ```
- Add one bullet per Python difference: a dropped overflow case, a recalibrated Large size, `RecursionError` instead of CRASH, the library ban, or the import line for helpers.

**E. Standard steps** (`TOPIC`, `NN` come from the task)

- [ ] Write the tests (B) for every exercise in the topic.
- [ ] Write the stubs (A), then snapshot them:
  ```bash
  for d in topics/TOPIC/*/; do n=$(basename "$d"); cp "$d$n.py" ".starter/TOPIC/$n/"; done
  ```
- [ ] Red: `./dsa test NN --py`. Expected: every line FAIL, and `0/K passing`. A BUILD-ERROR is a stub or test bug.
- [ ] Write the solutions (C).
- [ ] Green: `./dsa verify NN --py --starters`. Expected: every `PASS … (solution)` line, and `verify: OK`.
- [ ] Large timing: for each exercise with a Large test, run `DSA_PY_ARGS=--durations=0 ./dsa test NN/<name> --py --solution` (Task 2 adds the `DSA_PY_ARGS` passthrough). Expected: the large test ≤ 0.5 s in the durations report.
- [ ] Brute-force rejection: paste the "Brute force" approach into the stub, then run `DSA_RUN_TIMEOUT=20 ./dsa test NN/<name> --py`. Expected: FAIL (assert_fast) or TIMEOUT. Then run `./dsa reset NN/<name> --py`.
- [ ] Add the `## Python` section (D) to each `PROBLEM.md`.
- [ ] Check that nothing else changed:
  ```bash
  git diff --stat -- 'topics/TOPIC' | grep -vE '\.py |PROBLEM.md'
  ```
  Expected: no `.hpp`, `test.cpp` or README lines.
- [ ] Commit:
  ```bash
  git add topics/TOPIC solutions/TOPIC .starter/TOPIC
  git commit -m "Add Python versions for topic NN"
  ```

---

## Master Checklist

- [ ] Task 1: `common/python/dsa_helpers.py` + helper tests + `.gitignore`
- [ ] Task 2: `./dsa --py` (test/list/reset/verify) + self-test + root README section
- [ ] Task 3: worked example `02_arrays_hashing/two_sum` (Python)
- [ ] Tasks 4–24: topics 02–22 (Task 4 covers the remaining 7 exercises of topic 02)
- [ ] Task 25: full verification, topic README one-liners, final check

**Total:** 169 Python stubs, test files, solutions and starters, plus 169 `## Python` sections.
