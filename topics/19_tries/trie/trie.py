# A set of lowercase words supporting insert, whole-word search and prefix search.
# Define your own node class (children as a dict or a 26-slot list, either is fine).

class Node:

    def __init__(self, value) -> None:
        self.value = value
        self.children = [None for i in range(26)]
        self.terminal = False

    def add_child(self, value) -> None:
        ## map value to an idx from 0 to 25 -> represents position in self.children
        idx = ord(value) - ord("a")
        self.children[idx] = Node(value)
        return self.children[idx]
    
    def return_child(self, value):
        ## returns Node if value exists in self's children; else None
        idx = ord(value) - ord("a")
        return self.children[idx]
        


class Trie:
    def __init__(self) -> None:
        # TODO: set up the root node here; root should just be empty string
        self.root = Node("")

    # Add `word` (may be empty; inserting a word twice is fine).
    def insert(self, word: str) -> None:
        # TODO: implement
        current_node = self.root
        for char in word:
            # check if char is in the children of current_node
            next_node = current_node.return_child(char)
            if not next_node:
                # create a node and add it to the current_nodes children
                next_node = current_node.add_child(char)
                
            current_node = next_node

        current_node.terminal = True
        

    # True iff `word` was inserted exactly (a mere prefix of an inserted word is not a word).
    def search(self, word: str) -> bool:
        # TODO: implement
        current_node = self.root

        for char in word:
            next_node = current_node.return_child(char)
            if not next_node:
                return False
            else:
                current_node = next_node

        return current_node.terminal == True

    # True iff some inserted word starts with `prefix` (a word is a prefix of itself).
    # startsWith("") must be true once at least one word has been inserted.
    def startsWith(self, prefix: str) -> bool:
        # TODO: implement
        current_node = self.root

        for char in prefix:
            next_node = current_node.return_child(char)
            if not next_node:
                return False
            else:
                current_node = next_node

        return True
