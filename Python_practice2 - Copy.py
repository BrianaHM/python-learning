#1
age = input("Age: ")
print(age + "1")
print(int(age) + 1)

#2
hours = input("Hours: ")
rate = 12
print(int(hours) * rate)

#3
tix = float(input("Enter ticket price: "))
tixam=float(input("Enter amount paid: "))
total = tixam - tix
print(total)
#4
x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
if x > y:
    print(f"{x} is greater than {y}")
elif x == y:
    print(f"{x} is equal to {y}")
else:
    print(f"{x} is less than {y}")
#5
colors = ["red", "green", "blue", "yellow"]
print(colors[1])
print(colors[-1])
print(colors[1:3])
print(len(colors))

#6
scores = [72, 88, 91]
scores.append(95)
scores[0] = 80
removed = scores.pop(1)
print(scores)
print(removed)
#.pop
#7
list = [ ]
x = input("Enter a number: ")
y = input("Enter another number: ")
z = input("Enter a third number: ")
list.append(x)
list.append(y)  
list.append(z)
for i in list:
    total += int(i)

print(f"Total: {total}")
#8

#9
students = [['Maya', 84], ['Mkie', 91], ['Lina', 78]]
for i in students:
    if i[0] == 'Mkie':
        print(f"{i[0]} found")
    if i[0] == 'Lina':
        print(f"{i[0]} has scored {i[1]}")
#10
students[0][1] = 82
students.append(['Alex', 88])
print(students)
#11
inventory = [['pens', 12], ['notebooks', 7]]
print(inventory[1][1])

#12

#13

#14
#17 
number = 0
while number < 5:
    number = number + 1
    if number == 3:
        break
    print(number)
print("Done")

#18
count = 0
while count < 4:
    count = count + 1
    if count == 2:
        continue
    print(count)

#19
# numlist = []
# while True:
#     x = int(input("Please enter a number: "))
#     if x ==-1:
#         break
#     elif x == 0:
#         continue
#     else:
#         numlist. append(x)
# print(numlist)

#20
# def add_student(records, name, score):
#     records.append([name, score])

# records = []
# count = 0
# while True:
#     name = input("Enter student name (or 'exit' to finish): ")
#     if name.lower().strip() == 'exit':
#         break
#     count += 1
#     if count % 2 ==0:
#         score = int(input("Enter student score: "))
#         add_student(records, name, score)
# print(records)