#this is a list
stuID = [ ['Dina', 1101],
    ['Alex', 1102],
    ['Mary', 1013],
    ['Mike', 1104]
#testing to make sure code still works if you add more people
##    ['Sherri', 1109]
]
#this is a dictionary
stdScore = {'1101': 99,
    '1104': 100,
    '1013': 89,
    '1102': 78
##    '1109': 43
}
#this turns the dictionary to a list so we can use it (specifically the eys which we need
items1 = list(stdScore)
i = 0
#searches through stuID list
while i < len(stuID):
    stdName=stuID[i][0]
    stdID2=stuID[i][1]
    h=0
#searches through stdScore dictionary
    while h < len(stdScore):
#finds the id in items
         stdScore2 = items1[h]
#makes sure the key value is a string so when we runit throughthe dict it matches
         stdScore2s=str(stdScore2 )
#Testing to see how the indexes work
##         print(stdScore2)
##         print(int(items1[h]) == stdID2)
##         print('h',h)
##         print('i',i)
##         print('break')
         if int(items1[h]) == stdID2:
             print(stdName, stdID2, stdScore[stdScore2s])
         h=h+1    
    i = i + 1


##The program starts with a list and a dictionary. I turned the dictionary into a list adding it to a varible to keep the original code intact.
##I used a while loop to search the stuID list for the names and id's I then have another while loop that searches throgh the stdScore dict.
##Both loops only run for their length needing no break statement. I them make a variable taht will make the score from the list into a string,
##this makes sure when I search the dict key for the value it will not create an error. I use an if statement to comepare the list index value to the
##stuID index item, if they match then I print the name, id , and score. If they do not match then the program will increase the h until it finds a value
##that matches. It will then increase i andd start from the beginning of the original loop 
##
