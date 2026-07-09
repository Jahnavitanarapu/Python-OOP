'''
What is oop?
Object Oriented Programming

class:class is a blueprint (syntax:class classname)
object:object is a real world entity (syntax: obj_name=class())
for one class we can create more objects you want
__ini__(self):it is a constructor used in oops whenever we create an object automaticcaly constructor call.we dont call it asspecially
def mathod_name(self):it is method defined inside the class

Four pillars of oops:
*Inheritance
*polymorphism
*encapsulation
*abstraction

'''

'''class Animal:
    def __init__(self):
        print("eating")
eat=Animal()'''

#by using parameters
class Animal:
    def __init__(self,name): # self means current object
        self.name=name
        print(self.name)
ani=Animal("Dog")