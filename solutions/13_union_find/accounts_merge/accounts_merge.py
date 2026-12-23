# Approach: union-find over account indices; the first account to list an email owns it, and a later account listing it is united with the owner. Then group the emails by root, sort, and prepend the name.
# Key insight: shared emails are the edges between accounts, so connected components of accounts are exactly the people.
# Time: O(N alpha(N) + N log N) for N emails  Space: O(N)
# Brute force: repeatedly merge any two accounts that share an email until no pair does, O(accounts^2 * emails) per pass.
def accountsMerge(accounts: list[list[str]]) -> list[list[str]]:
    n = len(accounts)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    owner: dict[str, int] = {}
    for i, account in enumerate(accounts):
        for email in account[1:]:
            if email not in owner:
                owner[email] = i
            else:
                parent[find(i)] = find(owner[email])
    groups: dict[int, list[str]] = {}
    for email, acc in owner.items():
        groups.setdefault(find(acc), []).append(email)
    return [[accounts[root][0]] + sorted(emails) for root, emails in groups.items()]
