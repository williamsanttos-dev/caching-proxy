from abc import ABC, abstractmethod


class Cache(ABC):

    @abstractmethod
    def get(self, key):
        pass

    @abstractmethod
    def set(self, key, value):
        pass

    def delete(self, key):
        pass

    def clear(self):
        pass


class InMemoryCache(Cache):
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value

    def delete(self, key):
        return self.data.pop(key)

    def clear(self):
        self.data = {}
