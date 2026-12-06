##std=('Ali', 84,True)
##print(len(std))
##s = std[0]
##print(s)
##
##std[0]='Aref'
##std=(('Ali', 84,True), ('Merry',89, False))
##print(std[1][0])
std=(('Alex', 10011,), ('Ali', 10010,),('Merry',11001), ('Mark',11100))
stdGrade=[[10011,89],[10010, 90],[11001, 60],[ 11100, 91]]

i = 0
##while i < len(std):
##    name =std[i][0]
##    ids=std[i][1]
##    ids2 =stdGrade[i][0]
##    grade=stdGrade[i][1]
##    if ids2 == ids:
##        if grade<= 60:
##                print(std[i][0], ",youre a FAILURE")
##        elif grade >60:
##                print(std[i][0],",youre awesome")
##    i=i+1

while i < len(std):
    name= std[i][0]
    ids= std[i][1]
    c=0
    while c < len(stdGrade):
        grade=stdGrade[c][1]
        if ids == int(stdGrade[c][0]):
            if grade <= 60:
                print(name, "FAILED")
                break
        c=c+1
    i=i+1
