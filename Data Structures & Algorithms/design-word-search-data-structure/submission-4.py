class Node:
    def __init__(self, c=""):
        self.c = c
        self.children = {}
        self.finish = False


class WordDictionary:

    def __init__(self):
        self.head = Node()

    def addWord(self, word: str) -> None:
        cur = self.head
        for i, c in enumerate(word):
            if c not in cur.children:
                newChar = Node(c)
                cur.children[c] = newChar
            if i == len(word) - 1:
                cur.children[c].finish = True
            cur = cur.children[c]

    def search(self, word: str) -> bool:
        def dfs(node, rem) -> bool:
            if len(rem) == 0:
                if node.finish:
                    return True
                return False
            if len(rem) > 0:
                if rem[0] == ".":
                    if len(node.children.values()) == 0:
                        return False
                    for child in node.children.values():
                        if dfs(child, rem[1:]):
                            return True
                    return False
                elif rem[0] in node.children:
                    return dfs(node.children[rem[0]], rem[1:])
                else:
                    return False
            return True
        return dfs(self.head, word)
        


