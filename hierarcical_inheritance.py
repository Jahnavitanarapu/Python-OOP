'''
Hierarcical Inheritance
having  one parent class and two child class
parent class
  |
child class1(parent class)
   |
child class2(parent class)
   
'''
class Father:
    def eat(self):
        print("Eating")
class child_1(Father):
    def write(self):
        print("writing")
class child_2(Father):
    def play(self):
        print("playing")
c1=child_1()
c1.eat()
c2=child_2()
c2.eat()
c2.play()
#c2.write()#it throws error because it is a child_1 class method,so child_2 doesnot inherit the properties of child_1
