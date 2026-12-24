class TreeNode:
    val: str
    end: bool
    branches: dict

    def __init__(self, val = "", end = False, branches = None):
        self.val = val
        self.end = end
        if branches is None:
            self.branches = {}

class PrefixTree:

    root: TreeNode

    def __init__(self):
        self.root = TreeNode("root")

    def insert(self, word: str) -> None:
        parent = self.root
        for letter in word:
            letter_node = parent.branches.get(letter)
            if letter_node is None:
                letter_node = TreeNode(letter)
                parent.branches[letter] = letter_node
            parent = letter_node
        parent.end = True

    def search(self, word: str) -> bool:
        letter_node = self.root
        for letter in word:
            letter_node = letter_node.branches.get(letter)
            if letter_node is None:
                return False
        return letter_node.end

    def startsWith(self, prefix: str) -> bool:
        letter_node = self.root
        for letter in prefix:
            letter_node = letter_node.branches.get(letter)
            if letter_node is None:
                return False
        return True
