# DSA Refresher: C++ Exercises

Hands-on exercises for every topic in [`dsa-refresher-plan.md`](dsa-refresher-plan.md).
Each topic folder has a checklist README; each exercise has a problem statement,
a stub for you to fill in, and a test suite.

## Quick start
```bash
./dsa test 02/two_sum     # build + run one exercise
./dsa test 02             # every exercise in a topic, one line each
./dsa list                # untouched / edited / failing / passing (plus build-error / timeout / crash)
```
Requirements: Apple clang (Xcode command line tools) and CMake ≥ 3.20. Nothing else to install.

## Working an exercise
1. Read `topics/NN_topic/<name>/PROBLEM.md`. It ends with the target complexity and, where useful, a CLRS pointer.
2. State the brute force and its complexity, then edit `<name>.hpp`. Don't edit `test.cpp`.
3. Run `./dsa test NN/<name>`. The tests cover examples, edge cases, a randomized check
   against brute force, and (for some exercises) a large input that a slow algorithm fails.
4. Stuck for 30–40 minutes? Hints are folded at the bottom of PROBLEM.md. After that, read
   `solutions/NN_topic/<name>/<name>.hpp` and record the missed insight in your error log.

## Re-solving (spaced repetition)
`./dsa reset NN/<name>` saves your current attempt to `.attempts/` and restores the
blank stub, so you can re-solve at ~3 days, ~1 week, and ~3 weeks.

## Solving in Python
Every command takes `--py` to work on the Python version of an exercise instead:
```
./dsa test 02/two_sum --py              # run your Python solution
./dsa test 02 --py                      # every Python exercise in a topic
./dsa test 02/two_sum --py --solution   # run the reference solution
./dsa reset 02/two_sum --py             # back up your .py attempt and restore the stub
```
- The stub is `<name>.py`, next to the `.hpp` in the same exercise folder. Needs `python3` with
  `pytest` installed (`DSA_PYTHON` picks another interpreter; `DSA_PY_ARGS` adds pytest options).
- Progress in either language counts. `./dsa list` shows both, C++ first, then Python
  (`-` means the exercise has no Python version yet).
- The overflow and sanitizer lessons are C++-only; Python has no equivalent.
- Python result words are the same. BUILD-ERROR means pytest could not load your file (syntax error, bad
  import), and CRASH means the test process died some other way.

## Result words
| Word | Meaning |
|---|---|
| PASS / FAIL | Tests passed / at least one check failed |
| BUILD-ERROR | Your header doesn't compile; compiler output is shown |
| TIMEOUT | Killed after 60 s (`DSA_RUN_TIMEOUT` overrides): infinite loop or wrong complexity class |
| CRASH | AddressSanitizer / UBSan caught a memory error or undefined behavior; read the report |

## CLRS
Topic READMEs have a "CLRS quick reference" table; PROBLEM.md files point to specific
sections when one directly helps. Every pointer gives both 3e and 4e numbering, the section
title, what to read, a time budget, and a "skip if" check. All of it is optional.

## Layout
`topics/` (your work) · `solutions/` (references; don't peek early) · `common/` (test helpers)
· `.starter/` (pristine stubs used by reset) · `docs/superpowers/` (design spec and build plan)
