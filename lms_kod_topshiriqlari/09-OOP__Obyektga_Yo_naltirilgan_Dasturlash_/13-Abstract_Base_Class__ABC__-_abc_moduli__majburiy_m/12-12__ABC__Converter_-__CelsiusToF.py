from abc import ABC, abstractmethod
class Converter(ABC):
    @abstractmethod
    def convert(self, value):
        pass
class CelsiusToF(Converter):
    def convert(self, value):
        return round(value * 9 / 5 + 32, 1)
print(CelsiusToF().convert(int(input())))