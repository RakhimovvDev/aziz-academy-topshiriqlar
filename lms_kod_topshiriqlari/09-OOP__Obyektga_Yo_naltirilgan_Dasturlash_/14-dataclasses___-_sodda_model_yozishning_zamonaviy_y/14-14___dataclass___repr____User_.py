from dataclasses import dataclass
@dataclass
class User:
    username: str 
    age: int 
parts = input().split()
print(User(parts[0], int(parts[1])))