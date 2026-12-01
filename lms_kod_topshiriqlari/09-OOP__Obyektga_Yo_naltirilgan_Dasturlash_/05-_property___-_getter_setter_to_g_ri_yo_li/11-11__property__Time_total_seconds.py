class Time:
    def __init__(self, m: int, s: int):
        self._m = m 
        self._s = s 
    @property
    def total_seconds(self) -> int:
        return self._m * 60 + self._s 
    
m,s = map(int, input().split())
t = Time(m, s)
print(t.total_seconds)