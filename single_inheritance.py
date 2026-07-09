'''
single inheritance
in single inheritance we have only one parent class and one child class 
acquiring the properties of parent class to the child class

parent class
  |
child class
'''
class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("Bow Bow")
d=Dog()
d.eat()
#here eat()method not in the dog class but it calls,because the dog is the child class that inherits the properties of the parent class
