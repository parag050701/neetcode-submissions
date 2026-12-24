class TrieNode:

    def __init__(self):
        self.children = {}
        self.end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        x = self.root
        for ch in word:
            if ch not in x.children:
                x.children[ch] = TrieNode()
            x = x.children[ch]
        x.end = True

    def search(self, word: str) -> bool:
        x = self.root
        for ch in word:
            if ch not in x.children:
                return False
            x = x.children[ch]
        return x.end
            
    def startsWith(self, prefix: str) -> bool:
        x = self.root
        for ch in prefix:
            if ch not in x.children:
                return False
            x = x.children[ch]
        return True
        