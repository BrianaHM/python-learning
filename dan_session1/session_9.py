##x = 2000
##while x:
##    x-=1
##    if x%2 != 0:
##        continue
##    print(x)
##    
##x = 6
##while x:
##    print(x)
##    x-=1
##    if x == 3:
##        break
##    
##else:
##    print("done")
##while True:
##    print('Snakes')

##while True:
##    name = input('Enter name')
##    if name == '#':
##        break
##    print('Hello', name)

##while True:
##    name = input('Please write name:  (or type stop to exit)')
##    if name.lower().strip() =='stop' or name.lower().strip()== 'quit':
##        print('Thank you for playing goodby!')
##        break
##    print(name)

##while True:
##    num=int(input("Please enter number: (or print a number 2.5 or below"))
##    if num > 2.5 :
##        if num % 2 == 0:
##            print('even')
##        else:
##            print('odd')
##    else:
##        print('Number is too low goodbye!')
##        break
##n = input('Enter number')
##    if n = stop:
##        break
##    else:
##        n=int(n)

##while True:
##    num_1=float(input('Enter number: (or enter 101.1 to break) '))
##   
##    num_2=float(input('Enter number: (or enter 101.1 to break) '))
##    if num_2 == 101.1:
##        break
##    
##    if num_2 == 1:
##     print('Error num2 can not be 1 we can not divide by 0. Please try again.')
##     continue
##    
##    num_3= (num_1**2 +1)/(num_2 - 1)
##    print(num_3, 'is the result.')

def mathproblem(x,y):
    return(x**2 +1)/(y - 1)

while True:
    x =float(input('Enter number: (or type 101.1 to break)'))
    if x == 101.1:
         break
    y =float(input('Enter number: '))
    if y == 1:
        print('Error num2 can not be 1 we can not divide by 0. Please try again.')
        continue
        
    print(mathproblem(x,y))
    
    







