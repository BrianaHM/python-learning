f=open('hello.txt')
#if they are on the same folder path is not needed if different file need r ad use the file ppath
#f=open(r'C:/Users/YourUsername/Documents/hello.txt')  # Example of using a full file path or f=open('C:\\Users\\YourUsername\\Documents\\hello.txt') for Windows
# r = read for deault open a file for read only f=open('hello.txt','r')
#w write open a file for overwrite f=open('hello.txt','w')
#a append open a file for append just add to end f=open('hello.txt','a')
#r+ read and write open a file for both reading and writing f=open('hello.txt','r+')
#x create open a file for creation, if the file already exists the operation will fail f=open('hello.txt','x')
#print(f.read())
#print(f.readline())
#print(f.readline())
#each only reads the file once, so if you want to read it again you need to reopen the file or use f.seek(0) to reset the file pointer to the beginning of the file.
#i=1
#for line in f:
    # if 'spaghettis' in line:
        # print(line, i)
         #break
     #i+=1
    

print(f.readlines())
#prints for a list of strings 
f.close()

# f=open('hello.txt','w')
# f.write('hello world')
# f.close()

# f=open('hello.txt','w')
# f.write('hBriana')
# f.close()

# f=open('hello.txt')
# print(f.read())
# f.close()

# f=open('hello.txt','a')
# f.write('\nhello world')
# f.close() 

# f=open('hello.txt')
# print(f.read()) 
# f.close()

# f=open('hello.txt','r+')
# f.write('hello mom')
# f.close()

# f=open('hello.txt')
# print(f.read())
# f.close()

f=open('hello.txt','w')
lines=['hello world\n','hello mom\n','hello dad\n']
f.writelines(lines)
f.close()

f=open('hello.txt')
print(f.read())
f.close()

# f.flush()  # flushes the internal buffer to the file, ensuring that all data is written to disk. This is useful when you want to make sure that the data is saved immediately, especially in cases where the program might crash or be terminated unexpectedly.
with open('hello.txt') as f:
    print(f.read())

# w, a, and r+ modes automatically create the file if it does not exist, while r mode will raise an error if the file does not exist.
#x mode is used to create a new file, and it will raise an error if the file already exists. This is useful when you want to ensure that you are creating a new file and not overwriting an existing one.
# to delete a file you can use the os module in python, for example:
# import os
# # os.remove('m=helo.txt')

# if os.path.isfile('hello.txt'):
#     f=open('hello.txt', 'w')
#     f.write('abcdefghijklmnopqrstuvwxyz')
#     f.close()
# else:
#     print('file does not exist')

# #file pointer is a reference to the current position in the file, and it is used to keep track of where the next read or write operation will occur. When you open a file, the file pointer is initially set to the beginning of the file. As you read or write data, the file pointer moves forward accordingly. You can use the f.seek() method to move the file pointer to a specific position in the file, and f.tell() to get the current position of the file pointer.
# f=open('hello.txt')
# print(f.tell())  # prints the current position of the file pointer
# f.read(5)  # reads the first 5 characters of the file
# print(f.tell())  # prints the current position of the file pointer after reading 5 characters
# print(f.read(5))  # reads the next 5 characters of the file
# print(f.read())  # reads the remaining characters of the file
# print(f.tell())  # prints the current position of the file pointer after reading the remaining characters

while True:
    try:
        std_name = input('Enter your name: press q to quit: ')
        if std_name.strip().lower() == 'q':
            break
        grade = int(input('Enter your grade: '))

        if grade > 70 and grade <= 110:
            print(f'Congratulations {std_name}, you passed with a grade of {grade}.')
            f=open('std.txt','a')
            f.write(f'{std_name}, {grade}, passed\n')
            f.close()
        else if grade <= 70 and grade >= 0:
            print(f'Sorry {std_name}, you failed with a grade of {grade}.')
            f=open('std.txt','a')
            f.write(f'{std_name}, {grade}, failed\n')
            f.close()
            
        else:
            print(f'Sorry {std_name}, the grade {grade} is invalid. You have been flagged for cheating. The cops are coming :)')
    except Exception as e:
        print(f'Invalid input: {e}. Please enter a valid grade.')
        continue

f=open('std.txt')
print(f.read())