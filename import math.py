import math

class Circle:
    def __init__ (self, radius):
        self.radius=radius
    def setArea (self):
        return math.pi*self.radius**2
    def getCircumfrence (self):
        return 2*math.pi*self.radius
circles = []
for i in range(0,101, 2):
    c =Circle(i)
    circles.append(Circle(i))

print(circles)
# print(c.getCircumfrence())
# print(c.setArea())
def printCircles (circles):
    for n in circles:
        print(n.radius, n.getCircumfrence(), n.setArea())

printCircles(circles)
def reverseList(a):
    if len(a) == 0:
        return []
    return [a[-1]]+reverseList(a[:-1])

print(reverseList(circles))