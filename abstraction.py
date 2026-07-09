'''
Abstraction means hiding the implementation details and showing only the essential functionality to the user

in python abstraction supports by using the abc module.We create an abstract class by inheriting from  
ABC and define abstract methods using the @abstractmethod decorator
'''
from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("Bark")
d=Dog()
d.sound()