from abc import ABC, abstractmethod
class Storage(ABC):
    @abstractmethod
    def save(self, item):
        pass
class MemoryStorage(Storage):
    def __init__(self):
        self.data = []
    def save(self, item):
        self.data.append(item)
    def count(self):
        return len(self.data)
items = input().split()
s = MemoryStorage()
for it in items:
    s.save(it)
print(s.count())