# Class_python
class Car:
    wheels = 4

    def __init__(self,color,style,Electric_Vehicle):
        self.color = color
        self.style = style
        self.Electric_Vehicle = Electric_Vehicle

c = Car('Pink', 'SUV', True)
print(c)
print(c.color)
c.style = 'Two door'

if c.Electric_Vehicle:
    print('Electric Vehicle')
else:
    print('Not')
