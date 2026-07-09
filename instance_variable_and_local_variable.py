'''
Instance Variables
Instance variable means start with self.variable_name(self.age)
This variables are stored in object
Instance variables can be accessed outside of the method

Local Variables
Local Variables are lokks like variable_name(age)
This variables cannot be stored in object
Local variables are disappeared when method ends or outside the method
'''
class Student:
    def __init__(self,name):
        self.name=name #instance variable
        age=90 #local variable,here it prints 90 beacuase inside the method only it access
        print(age)
    def display(self,msg):
        print(msg,self.name)
       # print(age)#here local variable cannot be acceseed in another method it throws an error (age is not defined)
ani=Student("Jahnavi")
ani_1=Student("Priya")
ani.display("Hello")
ani_1.display("HI")