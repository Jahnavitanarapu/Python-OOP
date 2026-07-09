'''
Inheritance
Inheritance is the process of acquiring the properties and methods of one class into another class

Types of Inheritance
1.Single Inheritance
2.Multilevel Inheritance
3.Multiple Inheritance
4.Heirarcical Inheritance
5.Hybrid Inheritance

note: Hybrid inheritance means combination of two or more inheritances.In python hybrid inheritance is not supported due to dimpnd problem
'''
class Parent:
    def eat(self):
        print("eating")
class Child(Parent):
    def play(self):
        print("playing")
c=Child()
c.eat()
 #here in child class there is no eat method but here the child can inherits the properties of parent class.Thats why python checks first eat method is present in childclass if it not present then it goes to parent class and check if in parent class the eat method found then it prints