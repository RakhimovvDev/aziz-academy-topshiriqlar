from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Square(Shape):
    def __init__(self, s):
        self.s = s 
    def area(self):
        return self.s * self.s 
class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w 
        self.h = h 
    def area(self):
        return self.w * self.h 
import sys
data = sys.stdin.read().split("\n")
n = int(data[0])
total = 0 
for i in range(1, n  + 1):
    parts = data[i].split()
    if parts[0] == "kv":
        total += Square(int(parts[1])).area()
    else:
        total += Rectangle(int(parts[1]), int(parts[2])).area()
print(total)