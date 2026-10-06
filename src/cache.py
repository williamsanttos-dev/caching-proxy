from abc import ABC, abstractmethod
from datetime import datetime


class Cache(ABC):

    @abstractmethod
    def get(self, key):
        pass

    @abstractmethod
    def set(self, key, value, ttl):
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
        TTL = 60 * 1000  # 1 min de ttl
        dt_ms = (datetime.now().timestamp()) * 1000
        expires_at = datetime.fromtimestamp((dt_ms + TTL) / 1000)
        self.data[key] = (value, expires_at)

    def delete(self, key):
        return self.data.pop(key)

    def clear(self):
        self.data = {}
