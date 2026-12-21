class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        cur = self
        for w in word:
            if w not in cur.children:
                cur.children[w] = TrieNode()
            cur = cur.children[w]
        cur.isWord = True
        
    def searchWord(self, word):
        cur = self
        for w in word:
            if w not in cur.children:
                return False
            cur = cur.children[w]
        
        return cur.isWord
    
    def startWithWord(self, word):
        cur = self
        for w in word:
            if w not in cur.children:
                return False
            cur = cur.children[w]
        return True

            
class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        self.root.addWord(word)

    def search(self, word: str) -> bool:
        return self.root.searchWord(word)

    def startsWith(self, prefix: str) -> bool:
        return self.root.startWithWord(prefix)
        
        