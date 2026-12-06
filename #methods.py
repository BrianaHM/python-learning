#Methods

class Car:
    wheels=4

    def __init__(self,color,style):
        self.color=color
        self.style = style
    #this is a method
    def showDescription(self):
        print('This car is a', self.color, self.style)
#this is a method a method is 
    def changeColor(self, color):
        self.color = color

c = Car('Red', 'Sedan')
c.showDescription()
c.changeColor('White')
c.showDescription()
