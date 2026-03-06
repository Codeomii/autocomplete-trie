from trie_node import TrieNode

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def autocomplete(self, prefix: str) -> list:
        results = []
        node = self.root

        # prefix traverse karna
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        # DFS helper function
        def dfs(current_node, path):
            if current_node.is_end_of_word:
                results.append("".join(path))
            for char, next_node in current_node.children.items():
                dfs(next_node, path + [char])

        dfs(node, list(prefix))
        return results