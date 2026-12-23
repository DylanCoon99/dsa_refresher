import pytest

from group_anagrams import groupAnagrams
from dsa_helpers import rng, rand_int, rand_string, assert_fast


# Group and word order are free, so sort inside each group and then sort the groups.
def normalize(groups):
    assert isinstance(groups, list), f"expected a list of groups, got {groups!r}"
    return sorted(sorted(g) for g in groups)


# Obviously-correct brute force: compare each word to the first member of every existing group.
def brute(strs):
    groups = []
    for w in strs:
        for g in groups:
            if sorted(g[0]) == sorted(w):
                g.append(w)
                break
        else:
            groups.append([w])
    return groups


def test_examples():
    got = groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalize(got) == normalize([["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])
    assert normalize(groupAnagrams([""])) == [[""]]
    assert normalize(groupAnagrams(["a"])) == [["a"]]


@pytest.mark.parametrize(
    "strs, want",
    [
        (["", "a", ""], [["", ""], ["a"]]),
        (["ab", "ba", "ab"], [["ab", "ab", "ba"]]),
        (["abc", "abd", "abe"], [["abc"], ["abd"], ["abe"]]),
        (["abc", "bca", "cab", "acb"], [["abc", "acb", "bca", "cab"]]),
        (["aab", "abb", "baa"], [["aab", "baa"], ["abb"]]),
        ([], []),
    ],
    ids=[
        "the empty string is its own group",
        "duplicate words stay duplicated",
        "no anagrams at all",
        "all anagrams of each other",
        "same letters but different counts are not anagrams",
        "empty input",
    ],
)
def test_edge_cases(strs, want):
    assert normalize(groupAnagrams(strs)) == normalize(want)


def test_randomized():
    for _ in range(300):
        strs = [rand_string(rand_int(0, 4), "a", "c") for _ in range(rand_int(1, 15))]
        assert normalize(groupAnagrams(strs)) == normalize(brute(strs)), f"strs={strs}"


def test_large_input():
    # 10^4 words of length 100 over a skewed alphabet (96 'a's plus 4 letters from b..z), so the
    # sorted keys share a long common prefix. Pairwise grouping re-sorts length-100 words ~10^7+ times.
    n = 10_000
    strs = []
    for _ in range(n):
        chars = list("a" * 96 + rand_string(4, "b", "z"))
        rng().shuffle(chars)
        strs.append("".join(chars))
    by_key = {}
    for w in strs:
        by_key.setdefault("".join(sorted(w)), []).append(w)
    want = normalize(list(by_key.values()))
    with assert_fast(2.0):
        got = groupAnagrams(strs)
    assert normalize(got) == want
