class Node:
    def __init__(self, key, val, next=None, last=None):
        self.val = val
        self.key = key
        self.next = next
        self.last = last


class LRUCache:
    def __init__(self, capacity: int):
        self.head = None   # MRU
        self.tail = None   # LRU
        self.cap = capacity
        self.ht = {}

    def _insert(self, key, value):
        node = Node(key, value, next=self.head)
        if self.head:
            self.head.last = node
        self.head = node
        if not self.tail:
            self.tail = node
        self.ht[key] = node

    def _remove(self, key):
        node = self.ht.pop(key)
        if node.last:
            node.last.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.last = node.last
        else:
            self.tail = node.last

    def get(self, key):
        if key not in self.ht:
            return -1
        val = self.ht[key].val
        self._remove(key)
        self._insert(key, val)
        return val

    def put(self, key, value):
        if key in self.ht:
            self._remove(key)
        elif len(self.ht) >= self.cap:
            self._remove(self.tail.key)
        self._insert(key, value)