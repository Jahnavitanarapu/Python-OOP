'''
super keyword
If there are two classes having the same method name,then i will create object for 2nd class then call the method
it will calls the class2 method only.
if i want to call the method in class 1 then i use super keyword

in simple words:Super is a keyword used to access method or constructor of parent class
'''

class Animal:
    def __init__(self,question):
        self.question=question
    def eat(self):
        print(self.question)
class Dog(Animal):
     def __init__(self,question):
        self.question=question
     def eat(self):
      print("Eating")
d=Dog("What are you doing?")
d.eat() 
#here it haves the same methods but it first print the dog class method,so if you want to print the animal class method first then we use super() keyword

#By using super keyword
class Animal:
    def __init__(self,question):
        self.question=question
    def eat(self):
        print(self.question)
class Dog(Animal):
     def __init__(self,question):
       super().__init__(question)
     def eat(self):
      super().eat()
      print("Eating")
d=Dog("What are you doing?")
d.eat() 