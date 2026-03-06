class TrieNode:
    def __init__(self):
        # Har node ke liye ek dictionary children store karega
        self.children = {}
        # Word ke end ko mark karne ke liye flag
        self.is_end_of_word = False