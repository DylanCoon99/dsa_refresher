# A set of lowercase words supporting insert, whole-word search and prefix search.
# Define your own node class (children as a dict or a 26-slot list, either is fine).
class Trie:
    def __init__(self) -> None:
        # TODO: set up the root node here
        pass

    # Add `word` (may be empty; inserting a word twice is fine).
    def insert(self, word: str) -> None:
        # TODO: implement
        pass

    # True iff `word` was inserted exactly (a mere prefix of an inserted word is not a word).
    def search(self, word: str) -> bool:
        # TODO: implement
        return False

    # True iff some inserted word starts with `prefix` (a word is a prefix of itself).
    # startsWith("") must be true once at least one word has been inserted.
    def startsWith(self, prefix: str) -> bool:
        # TODO: implement
        return False
