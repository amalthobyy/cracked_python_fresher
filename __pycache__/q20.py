from abc import ABC,abstractmethod


class Calculator(ABC):
    def __init__(self,id,name):
        self.id = id
        self.name = name


    @abstractmethod
    def add(self, x, y):
        pass


    @abstractmethod
    def subtract(self, x, y):
        pass


    @abstractmethod
    def multiply(self, x, y):
        pass


    @abstractmethod
    def divide(self, x, y):
        pass


class SubClass(Calculator):
    def add(self, x, y):
        return x + y


    def subtract(self, x, y):
        return x - y


    def multiply(self, x, y):
        return x * y


    def divide(self, x, y):
        if y != 0:
            return x / y
        else:
            return "can't divide by zero"
       
operator = SubClass(1,"Basic Calculator")


print("Addition:",operator.add(25,5))
print("Subtraction:",operator.subtract(25,5))
print("Multiplication:",operator.multiply(25,5))
print("Division:",operator.divide(25,5))