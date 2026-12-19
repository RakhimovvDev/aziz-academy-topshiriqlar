from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
a, b = map(int, input().split())
print(Point(a, b))