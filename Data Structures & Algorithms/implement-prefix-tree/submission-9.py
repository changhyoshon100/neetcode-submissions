class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True
    
    def searchWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return cur.isWord
    
    def startsWithWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return True


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        node.addWord(word)

    def search(self, word: str) -> bool:
        node = self.root
        return node.searchWord(word)
        

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        node.startsWithWord(prefix)
        return node.startsWithWord(prefix)
        
        