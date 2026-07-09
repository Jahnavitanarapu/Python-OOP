'''
Polymorphism

poly means many
morph meaans forms

simple words one thing behaving in many forms

overridding is the example of polymorphism

overridding=when a child class provides its own implementation for a method that  already exists in a parent class
'''
class Dog:
    def sound(self):
        print("Dog barks")
class Cat:
    def sound(self):
        print("cat meows")
d=Dog()
c=Cat()
d.sound()
c.sound()