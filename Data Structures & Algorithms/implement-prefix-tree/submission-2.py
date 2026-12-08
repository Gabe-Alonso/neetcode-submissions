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
                newNode = Node(c)
                cur.children[c] = newNode
            if i == len(word) - 1:
                cur.children[c].finish = True
            else:
                cur = cur.children[c]

    def search(self, word: str) -> bool:
        cur = self.head
        def dfs(node, rem) -> bool:
            if not node:
                return False
            if len(rem) == 0:
                if node.finish:
                    return True
                return False
            if rem[0] not in node.children:
                return False
            return dfs(node.children[rem[0]], rem[1:])
        return dfs(cur, word)
            

    def startsWith(self, prefix: str) -> bool:
        cur = self.head
        def dfs(node, rem) -> bool:
            if not node:
                return False
            if len(rem) == 0:
                return True
            if rem[0] not in node.children:
                return False
            return dfs(node.children[rem[0]], rem[1:])
        return dfs(cur, prefix)
        