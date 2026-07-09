'''
Multiple Inheritance
here in this case we have 2 parent class and 1 child class
father
 |
mother
 |
son(father,mother)
'''


class Father:
    def eat(self):
        print("Eating")
class Mother:
    def cook(self):
        print("Cooking")
class son(Father,Mother):
    def play(self):
        print("playing")
p=son()
p.eat()
p.cook()
#here having the two parent classes and one child class,so this child can inherts the properties of both parent classes