mydict = { 'Model':'i8',
           'Year':[[2022,'red'],
                   [2023, 'blue'],
                   [2023,'black'],
                   [2024,'gray']]
                   }

userinput = int(input("Please enter a car year to see if we have it! "))

if userinput.strip().lower() in mydict:
        print("beep")
else:
        print("not avaliable")
