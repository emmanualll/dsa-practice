class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class Trie:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        cur = self.root
        for char in word:
            if char not in cur.children:
                cur.children[char] = TrieNode()
            cur = cur.children[char]
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        cur = self.root

        for char in word:
            if char not in cur.children:
                return False
            cur = cur.children[char]
        return cur.endOfWord

    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for char in prefix:
            if char not in cur.children:
                return False
            
            cur = cur.children[char]
        return True
        


# Trie (Prefix Tree):
# Each node contains a children dictionary and an endOfWord boolean.
# insert(): Traverse each character and create a new TrieNode() if it doesn't exist.
# Move to the child node and mark the last node's endOfWord = True.
# search(): Traverse the word; return False if a character is missing.
# Return endOfWord to ensure the complete word exists, not just its prefix.
# startsWith(): Traverse the prefix; return True if all characters exist.
# Difference: search() checks for a complete word; startsWith() checks only a prefix.
# Important: Use TrieNode() to create an object, not TrieNode (the class itself).
# Time: O(L) per operation | Space: O(N * L) worst case for N words of length L.