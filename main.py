from trie import Trie

if __name__ == "__main__":
    trie = Trie()

    # Words insert karte hain
    words = ["apple", "app", "application", "apt", "bat", "ball", "banana"]
    for word in words:
        trie.insert(word)

    # Dry Run Example
    print("Search 'app':", trie.search("app"))          # True
    print("Search 'appl':", trie.search("appl"))        # False
    print("StartsWith 'ap':", trie.starts_with("ap"))   # True
    print("Autocomplete 'ap':", trie.autocomplete("ap")) # ['app', 'apple', 'application', 'apt']
    print("Autocomplete 'ba':", trie.autocomplete("ba")) # ['bat', 'ball', 'banana']