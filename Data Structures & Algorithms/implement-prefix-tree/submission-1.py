class Node:
    def __init__(self, c=""):
        self.c = c
        self.children = {}
        self.finish = False

class PrefixTree:

    def __init__(self):
        self.head = Node()

    def insert(self, word: str) -> None:
        cur = self.head
        for i, c in enumerate(word):
            if c not in cur.children:
                newChar = Node(c)
                cur.children[c] = newChar
            if i == len(word) - 1:
                cur.children[c].finish = True
            cur = cur.children[c]
   

    def search(self, word: str) -> bool:
        cur = self.head
        for i, c in enumerate(word):
            if c not in cur.children:
                return False
            if i == len(word) - 1:
                if cur.children[c].finish:
                    return True
                else:
                    return False
            cur = cur.children[c]
                  
    def startsWith(self, word: str) -> bool:
        cur = self.head
        for i, c in enumerate(word):
            if c not in cur.children:
                return False
            if i == len(word) - 1:
                    return True
            cur = cur.children[c]