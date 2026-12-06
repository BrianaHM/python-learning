##a = 10
##b = 5
##c = 2
##
###if (a > b) and (a > c):
##    #print("a is greater ")
###elif (b>a) and (b > c):
##    #print(" b is greater")
##
###else:
##    #print(" c is greater")
##
###nested if is if you have an if inside an if statement
##x = 20 
##
##if x > 10:
##    print("above 10")
##    if x > 20 :
##        print("and also above 20!")
##    else:
##        print("but not  above 20")
    
##a = 33
##b = 200
##
##if b > a :
##    pass
#dont get error message it means I willl work it later

##stdName= input("What is your name?")
##stdGrade = int (input("What is yout grade?"))
##stdGpa = float(input("What is your gpa?"))
###when you press enter whatever you type will be stored in the variable
###you WILL get a string not a int
##print (stdName, " ", type(stdName))
##print (stdGrade, " ", type(stdGrade))
##print(stdGpa, " ", type(stdGpa))


#write program to read three integer from program and determine which is greater

a= float(input("Pick a: "))
b= float(input("Pick b: "))
c= float(input("Pick c: "))

if (a > b) and (a > c):
    print("a is greatest")
elif (b > a) and (b > c):
    print("b is greatest")
else:
    print("c is greatest")
