from abc import ABC, abstractmethod
class Validator(ABC):
    @abstractmethod
    def is_valid(self, value):
        pass
class LengthValidator(Validator):
    def is_valid(self, value):
        return "Ha" if len(value) >= 5 else "Yo'q"
print(LengthValidator().is_valid(input()))