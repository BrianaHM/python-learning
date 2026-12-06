class Vehicle():
    def __init__ (self, color):
        self.color= color

    def description(self):
        print(f'I am {self.color} vehicle.')

class Car(Vehicle):
    def __init__(self,color,style):
        super().__init__(color)
        self.style = style
    def description(self):
        print(f'I am {self.color} {self.style}')

    def setSpeed(self, speed):
        print(f'I am currently traveling at {speed} MPH')

v = Vehicle ('Blue')
c = Car ('Red', 'Truck')
v.description()
c.description()
c.setSpeed(900)