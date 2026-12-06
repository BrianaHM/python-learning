student = 'Maya'
credits = 15
gpa = 3.5
is_enrolled = True
print(type(student))
print(type(credits))
print(type(gpa))
print(type(is_enrolled))

print("\n")

score= 10
bonus = 4
score = score + bonus
bonus = bonus * 2
print(score, bonus)

print("\n")
a = 17
b = 5
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(2**3)
print(2+3*4)
print((2+3)*4)
print(17//5)
print(17%5)

print("\n")

word = "Python"
print(word[0])
print(word[-1])
print(word[1:4])
print(len(word))
print(word.upper())

print("\n")
name = "Maya"
credits = 15
print(name + " has earned " + str(credits) + " credits.")
print('"3"*2  equals an error while 3*2 equals 6')

print("\n")
name = "Maya" 
tickets = 3
price = 8
print (name + " bought " + str(tickets) + " tickets for $" + str(tickets * price) + ".")

print("\n")

a = 17
b = 5
a = a//b+ a%b
print(a, b)
b = b **2 - a
print(a, b)
a = a * 2+ b% 3
print(a, b)

print("\n")

word= "programming"
start = len(word)//3
stop = start + 4
piece = word[start:stop]
print(word[-2]+"-"+piece.upper())

print("\n")

price = "8" 
tickets = 3
total = int(price) * tickets
print("Total cost: $" + str(total))
print(total , type(total))
print("Total: $" + str(total))

print("\n")

score = 69

if score >= 90:
    print('Excellent')
elif score >= 70:
    print('Pass')
else:
    print('Try again')

print("\n")

credits = 112
fee_paid = True
if credits > 12 or fee_paid:
    print('qualified')

if credits > 12 and fee_paid:
    print('qualified')

print ("\n")

total= 50 
pickup = False
if pickup:
    print('Pickup order')
elif total >= 50:
    print('Free delivery')
else:
    print('Delivery fee $5')


