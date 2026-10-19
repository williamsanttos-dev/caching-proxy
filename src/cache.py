from abc import ABC, abstractmethod
from datetime import datetime


class Node:
    def __init__(self, key, value, expires_at):
        self.key = key
        self.value = value
        self.expires_at = expires_at
        self.prev = None
        self.next = None


class Cache(ABC):

    @abstractmethod
    def get(self, key):
        pass

    @abstractmethod
    def set(self, key, value):
        pass

    @abstractmethod
    def deleteNodeFromList(self, key):
        pass

    @abstractmethod
    def clear(self):
        pass


### A DOUBLY LINKED LIST ESTÁ ORDENADA POR LRU ###
### MENOS RECENTE USADO ---> MAIS RECENTE USADO ###
class InMemoryCache(Cache):
    TTL = 5 * 60 * 1000  # 5 min de ttl
    MAX_ENTRIES = 100  # memória total do cache (100 entradas)

    def __init__(self):
        self.data = {}
        self.head = None  # last recently used
        self.tail = None  # most recently used

    def get(self, key):

        aux = self.data.get(key)
        if aux == None:
            return aux
        elif aux is self.tail or self.head is self.tail:
            pass
        elif aux.prev == None:  # primeiro da lista
            aux.next.prev = None
            self.head = aux.next
            self.tail.next = aux
            aux.prev = self.tail
            self.tail = aux
            self.tail.next = None
        else:  # meio da lista
            aux.prev.next = aux.next
            aux.next.prev = aux.prev
            self.tail.next = aux
            aux.prev = self.tail
            self.tail = aux
            self.tail.next = None

        if len(self.data) > 10:
            self.listElements()
        return self.data.get(key)

    def set(self, key, value):
        if len(self.data) >= self.MAX_ENTRIES:
            self.cleanup()
            if len(self.data) >= self.MAX_ENTRIES:
                self.lru()

        expires_at = datetime.fromtimestamp(
            (((datetime.now().timestamp()) * 1000) + self.TTL) / 1000
        )

        node = Node(
            key,
            value,
            expires_at,
        )

        if self.head is None:
            self.head, self.tail = node, node
        else:
            node.next = None
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        self.data[key] = node
        self.tail = node
        return node

    def deleteNodeFromList(self, key):
        aux = self.head

        if self.head.next == None:  # Único elemento na lista
            self.data = {}
            self.head, self.tail = None, None
            return None
        elif aux.next == None:  # Último elemento da lista
            aux.prev.next = None
            self.tail = aux.prev  # node
            del self.data[aux.key]
            return self.tail
        elif aux.prev == None:  # Primeiro elemento da lista
            self.head = aux.next  # node
            aux.next.prev = None
            del self.data[aux.key]
            return aux.next
        else:  # Meio da lista
            aux.prev.next = aux.next
            aux.next.prev = aux.prev
            del self.data[aux.key]
            return aux

    def clear(self):
        self.data = {}
        self.head, self.tail = None, None

    def lru(self):
        self.deleteNodeFromList(self.head)

    def cleanup(self):
        aux = self.head
        while aux is not None:
            if aux.expires_at < datetime.now():
                self.deleteNodeFromList(aux.key)
            aux = aux.next

    def listElements(self):
        aux = self.head
        while aux is not None:
            if aux.prev is None and aux.next is None:
                print("---", None, aux.key, None)
            elif aux.prev is None:
                print("---", None, aux.key, aux.next.key)
            elif aux.next is None:
                print("---", aux.prev.key, aux.key, None)
            elif aux.next is not None and aux.prev is not None:
                print("--- ", aux.prev.key, aux.key, aux.next.key)
            aux = aux.next
