#Abstraction
from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
    @abstractmethod
    def perimeter_rectangle(self):
        pass
class shape2(ABC):
    @abstractmethod
    def square_area(self):
        pass
    @abstractmethod
    def square_perimeter(self):
        pass
class rectangle(shape):
    def __init__(self,l,b):
        
        self.length = l
        self.breadth = b
        
    def calculate_area(self):
        return self.length * self.breadth
    def perimeter_rectangle(self):
        return 2 * (self.length + self.breadth)

class square(shape2):
    def __init__(self,s):
        self.side = s
    def square_area(self):
        return self.side ** 2
    def square_perimeter(self):
        return self.side * 5
    

rec = rectangle(10,20)
print("area of rectangle",rec.calculate_area())
print()
print("perimter of rectangle",rec.perimeter_rectangle())
print()
sq = square(4)
print("area square",sq.square_area())
print("area perimeter",sq.square_perimeter())