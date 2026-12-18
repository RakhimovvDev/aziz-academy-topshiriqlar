from abc import ABC, abstractmethod

class Worker(ABC):
    @abstractmethod
    def work(self):
        pass
    
class Developer(Worker):
    def work(self):
        return "ishlayapti"
    
s = input().strip()

if s == "dev":
    print(Developer().work())
else:
    print("Worker abstrakt")