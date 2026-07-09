''''
Multilevel inheritance
in this have the multiple classes like
grandfather
   |
father(grandfather)
  |
daughter(father)
 means here father have access the properties of father and grandfather also
 and daughter access the properties of daughter,father,grandfather
'''

class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("Bow Bow")
class Puppy(Dog):
    def play(self):
        print("playing")
p=Puppy()
p.eat()#see here puppy access the properties of animal
p.play()
