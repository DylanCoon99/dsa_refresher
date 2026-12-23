import pytest

from accounts_merge import accountsMerge
from dsa_helpers import rand_int


# Rows may come back in any order; compare after sorting the rows.
def check(accounts, expected):
    got = accountsMerge(accounts)
    assert sorted(got) == sorted(expected), f"accountsMerge({accounts}) returned {got!r}, expected {expected} (rows in any order)"


# Brute force: keep merging any two groups that share an email until no pair does.
def brute(accounts):
    groups = [(a[0], set(a[1:])) for a in accounts]
    changed = True
    while changed:
        changed = False
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                if groups[i][1] & groups[j][1]:
                    groups[i][1].update(groups[j][1])
                    del groups[j]
                    changed = True
                    break
            if changed:
                break
    return sorted([name] + sorted(emails) for name, emails in groups)


def test_examples():
    check(
        [["A", "a@x", "b@x"], ["B", "c@x"], ["A", "b@x", "d@x"]],
        [["A", "a@x", "b@x", "d@x"], ["B", "c@x"]],
    )
    check([["A", "a@x"], ["A", "b@x"]], [["A", "a@x"], ["A", "b@x"]])
    check([["A", "a@x", "a@x", "b@x"]], [["A", "a@x", "b@x"]])


@pytest.mark.parametrize(
    "accounts, expected",
    [
        (
            [["John", "j1@m", "j2@m"], ["John", "j3@m"], ["Mary", "m@m"]],
            [["John", "j1@m", "j2@m"], ["John", "j3@m"], ["Mary", "m@m"]],
        ),
        (
            [["Ann", "a@m", "b@m"], ["Ann", "c@m", "d@m"], ["Ann", "b@m", "c@m"]],
            [["Ann", "a@m", "b@m", "c@m", "d@m"]],
        ),
        (
            [["Ann", "a@m", "b@m"], ["Ann", "c@m", "d@m"], ["Bob", "z@m"], ["Ann", "b@m", "c@m"]],
            [["Ann", "a@m", "b@m", "c@m", "d@m"], ["Bob", "z@m"]],
        ),
        ([["Zed", "b@m", "a@m", "b@m", "a@m"]], [["Zed", "a@m", "b@m"]]),
        ([["Q", "c@m", "a@m"], ["Q", "b@m", "c@m"]], [["Q", "a@m", "b@m", "c@m"]]),
        (
            [["K", "1@m"], ["K", "1@m", "2@m"], ["K", "2@m", "3@m"], ["K", "9@m"]],
            [["K", "1@m", "2@m", "3@m"], ["K", "9@m"]],
        ),
        ([["Solo", "s@m"]], [["Solo", "s@m"]]),
    ],
    ids=[
        "two people with the same name stay separate",
        "transitive merge A-B shares one email, B-C shares another",
        "transitive merge where the middle account comes last",
        "a single account with duplicate emails",
        "emails come back sorted",
        "a chain merges only through shared emails",
        "a single account with a single email",
    ],
)
def test_edge_cases(accounts, expected):
    check(accounts, expected)


def test_randomized_vs_repeated_merging():
    names = ["A", "B", "C"]
    for _ in range(300):
        # Email i belongs to name i % 3, so no email is ever listed under two names.
        pool = rand_int(3, 12)
        count = rand_int(1, 8)
        accounts = []
        for _ in range(count):
            who = rand_int(0, 2)
            row = [names[who]]
            for _ in range(rand_int(1, 4)):
                e = rand_int(0, pool - 1)
                e = e - e % 3 + who  # an email index owned by this name
                if e >= pool:
                    e = who  # who < 3 <= pool, so this stays in range
                row.append(f"e{e:02d}@m")
            accounts.append(row)
        check(accounts, brute(accounts))
