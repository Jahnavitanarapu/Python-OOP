'''
Encapsulation is the process of wrapping data & methods into a single class and protecting data from direct access
Encapsulation:this means protect the data
Access specifiers
.public (.self)
.protected(._self)  not recommended
.private(.__self)

by using private we can protect our data from others
private cannot be accessed easily
'''
class Bank:
    def __init__(self):
        self.balance=1000
b=Bank()
print(b.balance)#1000 beacause public

class Bank:
    def __init__(self):
        self._balance=1000
b=Bank()
print(b._balance)#1000 beacause protected ( not recommended)

class Bank:
    def __init__(self):
        self.__balance=1000
b=Bank()
print(b.__balance)#we cannot access directly

#we can access private variable by creating another method inside a class
class Bank:
    def __init__(self):
        self.__balance=1000
    def show_balance(self):
        print(self.__balance)
b=Bank()
b.show_balance()