##L = ['a','b',['cc', 'dd',['eee','fff']],'g','h' ]
##m = ['a',['bb', [ 'ccc', 'ddd'], 'ee', 'ff'], 'g', 'h']
##b = ['a', ['bb', 'cc'], 'd']
##
###the only one not a nested list the one on the outside
### a = 0, the entire section inside the nested list is =1, g is = 2 h = 3
###the item index for bb is 0 the nested list inside of it is 1  ee is 2 ff is 3
##b[1].append('xx')
##print(b)
##
####print(L)
####print(L[2])
####print(L[2][2])
####print(L[2][2][0])
##
##myList[2][1] = 77
##print(myList)
##
##myList[2][2][1] = "false"
##print(myList)
##b[1].remove('cc')
##print(b)
##
##print(len(L))
##print(len(L[2]))
##print(L[2])
##print(L[1])
myList= ['Ali', 5,[12, 66,[55,99],7], 44, 4]

##myList[2][2][0]=66
##if len(myList[2][2]) == 2:
##    myList[2][2].append(100)
##
##else:
##    myList[2][2].append(0)

if myList[2][3] % 2 == 0:
     myList[2][2].insert(0,myList[2][3])
else:
     myList[2][2].append(myList[2][3])

print(myList)
