from dataclasses import dataclass
@dataclass
class Book:
    title: str
    author: str 
    year: int
parts = input().split()
b = Book(parts[0], parts[1], int(parts[2]))
print(f"{b.title} - {b.author} ({b.year})")