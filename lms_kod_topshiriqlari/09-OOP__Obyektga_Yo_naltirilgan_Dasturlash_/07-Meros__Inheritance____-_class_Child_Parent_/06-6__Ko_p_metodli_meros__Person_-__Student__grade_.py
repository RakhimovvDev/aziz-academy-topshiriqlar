class Person:
    def __init__(self, name):
        self.name = name
class Student(Person):
    def __init__(self, name, score):
        super().__init__(name)
        self.score = score
    def grade(self):
        if self.score >= 90:
            return "A"
        if self.score >= 70:
            return "B"
        if self.score >= 50:
            return "D"
name = input().strip()
try:
    score = int(input().strip())
except ValueError:
    print("BAD")
else:
    if name and 0 <= score <= 100:
        s = Student(name, score)
        print(f"{s.name} {s.grade()}")
    else:
        print("BAD")