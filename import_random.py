import random
random_number=random.randint(1, 10)
#random number will be generated between 1 and 10
print(random_number)

random_float=random.random()
#random number will be generated between 0 and 1 float
print(random_float)

random_fruit=random.choice(['apple', 'banana', 'cherry'])
print(random_fruit)

# or 

colors = ['red', 'green', 'blue', 'yellow']
random_color = random.choice(colors)
print(random_color)

name = 'Bri'
age= 19
print(f"Hello, my name is {name} and I am {age} years old.")
x = 3
y = 5
print(f"The sum of {x} and {y} is {x + y}.")

def greet(name):
    return f"Hello, {name}!"
print(f"the greeting is: {greet('Bri')}")

list1 = [1, 2, 3]
list2=list1
#list 2 is a reference to list1, so changes to list2 will affect list1
list2.append(4)
print(list1)  # Output: [1, 2, 3, 4]

list3 = list1.copy()
#list3 is a copy of list1, so changes to list3 will not affect list1
#changes to list 1 will not affect list3 because list3 is a separate copy of the original list
list3.append(5)
list1.append(6)
print(list1)  # Output: [1, 2, 3, 4, 6]
print(list3)  # Output: [1, 2, 3, 4, 5]

#if you want to create a copy of a list that is independent of the original list, you can use the copy() method or the list() constructor. This way, changes made to the copied list will not affect the original list.
#use deepcopy() from the copy module to create a copy of a list that is independent of the original list, even if the list contains nested lists or other mutable objects. This way, changes made to the copied list will not affect the original list.

"hello".lstrip()  # Removes leading whitespace from the string
"hello".rstrip()  # Removes trailing whitespace from the string
"abcdefghijklmnopqrstuvwxyz".strip("aeiou")  # Removes leading and trailing vowels from the string
'abcdes'.split("e")  
# Splits the string into a list of substrings using "e" as the delimiter
'abcdefghiklmnopqrstuvwxyz'.split(",")
','.join(['apple', 'banana', 'cherry'])
# Joins the list of strings into a single string, with each element separated by a comma
'ehlloworld'.replace('e', 'a')
# Replaces all occurrences of 'e' with 'a' in the string

print('hello world'.find('o'), 'find')  # Returns the index of the first occurrence of 'o' in the string
print('hello world'.rfind('o'), 'rfind')  # Returns the index of the last occurrence of 'o' in the string
print('helloworld'.startswith('hello'), 'startswith')  # Returns True if the string starts with 'hello', False otherwise
print('helloworld'.endswith('world'), 'endswith')  # Returns True if the string ends with 'world', False otherwise
print('helloworld'.upper(), 'upper')  # Converts the string to uppercase
print('helloworld'.lower(), 'lower')  # Converts the string to lowercase
print('helloworld'.capitalize(), 'capitalize')  # Capitalizes the first letter of the string
print('helloworld'.title(), 'title')  # Capitalizes the first letter of each word in the string
print('helloworld'.swapcase(), 'swapcase')  # Swaps the case of each letter in the string
print('helloworld'.isalpha(), 'isalpha')  # Returns True if the string contains only alphabetic characters, False otherwise
print('helloworld'.isdigit(), 'isdigit')  # Returns True if the string contains only digits, False otherwise
print('helloworld'.isspace(), 'isspace')  # Returns True if the string contains only whitespace characters, False otherwise
print('helloworld'.isupper(), 'isupper')  # Returns True if the string contains only uppercase letters, False otherwise
print('helloworld'.islower(), 'islower')  # Returns True if the string contains only lowercase letters,
print('helloworld'.isnumeric(), 'isnumeric')  # Returns True if the string contains only numeric characters, False otherwise
print('helloworld'.isdecimal(), 'isdecimal')  # Returns True if the string contains only decimal characters, False otherwise
print('helloworld'.isidentifier(), 'isidentifier')  # Returns True if the string is a valid identifier, False otherwise
print('helloworld'.isprintable(), 'isprintable')  # Returns True if the string contains only printable characters, False otherwise
print('helloworld'.strip(), 'strip')  # Removes leading and trailing whitespace from the string