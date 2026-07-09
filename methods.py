'''
method can be declared inside the class
by calling the method only the program executes otherwise it prints nothing
methods also have the parameters and arduments
'''
class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(self.name)
        print(self.age)
ani=Student("Jahnavi",1)
ani_1=Student("Priya",4)
ani.display()
ani_1.display()

#methods with parameters
class Student:
    def __init__(self,name):
        self.name=name
    def display(self,msg):
        print(msg,self.name)
ani=Student("Jahnavi")
ani_1=Student("Priya")
ani.display("Hello")
ani_1.display("HI")