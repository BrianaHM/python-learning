#exponent is **
#floor division rounds result down to the nearest whole number //
# += x+=3 means x = x +3 same for the other operators
#not reversses the result, false if result is true (x<5 and x<10)
#== checks value
# is checks identity (same exact value in memory)

x = 5
y = 6
z = x
w = 5

print ( x is y)
print ( x is z)
print ( x is w ,'\n')


x = [1,2,5]
y = 6
z = x
w = [1,2,5]

print ( x is y)
print ( x is z)
print ( x is w ,'\n')

print ( x == y)
print ( x == z)
print ( x == w,'\n')

#in returns true if a sequence with sepcified value is present in te object
#nt in retrns if a sequence value is not prsent in ofbject

x = "Python is great"
y = "are"

print(y in x)

x = 10
b = "American University"
c = "can"
d = 20
z = 5

print(not((x>d) or (x>z)))
print(not((x>d) and (x>z)))
#work inside out. The inide is true but the not makes it false
#x bigger than d false x > z true (but false bacause and) (c in b is true) so result is true bc or statement
print((x>d) and (x >z) or (c in b))
print((x>d) and (x >z) or (c not in b),'\n')

print(x == d)
print(x != d)
print((x==d) and not (c not in b) ,'\n')
print((x!=d) and not (c not in b))
print(not (x>d or x > z) and (x == d/2))

print (7//2)
print (8%2)
print (111%2)
print (288271667236531929182273282727712871817%7)
