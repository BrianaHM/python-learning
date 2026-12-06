##D ={ 'define key':'value',
##     'define next value': 'value2"
##     }

##D={'name':'Bob',
##   'age':25,
##   'job':'Dev',
##   'city':'New York',
##   'email': 'bob@web.com'
##   }
##
###do not allow duplicates for keys
###values in dictiionaly an be any data type
##print(D['city'])
##
##myCar = {
##    'brand':'KIA',
##    'model': 'Forte',
##    'year': 2020,
##    'Electric' : False,
##    'colors': ['red', 'white', 'blue', 'black']
##    }
##print(myCar['brand'])
##print(len(myCar))
##print(len(D))
##print(len(D['city']))
###dict() mthod to makea dictionary.
##myDict1= dict(name="John", age = 27, country = "Germany")
##print(myDict1)
##
##x= myCar['model']
##myCar['year'] = 2023
##print(myCar)
##myCar['size'] = 'big'
##print(myCar)
##myCar.pop('size')
##myCar.clear()
#completely clears the dictionary

myCar = { 'build' : 'KIA',
          'model' : 'Forte',
          'year' : 2023,
          'EV' : False,
          "colors" : ['red', 'blue', 'pink']}
##myCar['weight'] = 'heavy'
##print(myCar['colors'][2])
##
##myCar['colors'][2] = 'lilac'
##print(myCar['colors'])
##print(len(myCar['colors']))
myCar['colors'].append('black')
print(myCar['colors'])
#use remove or pop
while True:
     x = input ("Name a color: or 1 to exit")

     if x == '1':
         break

     if x.lower().strip() not in myCar['colors']:
        myCar['colors'].append(x)
        print(myCar['colors'])
     else:
        continue
