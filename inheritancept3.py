class Base1:
    def __init__(self):
        self.str1='Apple'
        print(f'Class Base 1, has{self.str1}.')

class Base3:
    def __init__(self):
        self.str2 ="Kiwi"
        print(f'Class Base 2, has: {self.str2}')
class Derived(Base1, Base2):
    #super does not work with multi inheritance
    def __init__ (self):
        Base1.__init__(self)
        Base2.__init__(self)
    def printStrs(self):
        print(f' I have both {self.str1} and {self.str2}')

ob = Derived()
print(Derived())