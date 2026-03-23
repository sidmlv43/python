print("hello world")

# This is a comment

# variables
x = 'hello'
y = 'world'

n = 1
d = 1.2
b = True

# printing variables
print(x)
print(y)
print(n)
print(d)
print(b)

# concatenating strings
print(x + ' ' + y)
# arithmetic operations
print(n + d)
print(n * d)
print(n / d)
print(n - d)

# boolean operations
print(b and False)
print(b or False)
print(not b)    


# user input

name = input("What is your name? ")
print("Hello, " + name + "!")

x = input("Enter a number: ")
y = input("Enter another number: ")

print(x + y)  # This will concatenate the strings

# To perform arithmetic operations, we need to convert the input to numbers

p = int(input("Enter a number: "))
q = int(input("Enter another number: "))

# if the user enters a decimal number, it will cause an error. To handle that, we can use float instead of int

print(p + q)  # This will add the numbers
print(p * q)  # This will multiply the numbers
print(p / q)  # This will divide the numbers
print(p - q)  # This will subtract the numbers


# handling multiple inputs
a, b = input("Enter two numbers separated by a ',': ").split(',')
a = int(a)
b = int(b)

print(a + b)  # This will add the numbers

# handling multiple inputs with inline type casting
c, d = map(int, input("Enter two numbers separated by a ',': ").split(','))
print(c + d)  # This will add the numbers

# handling decimal numbers
r = float(input("Enter a decimal number: "))
s = float(input("Enter another decimal number: "))

print(r + s)  # This will add the decimal numbers
print(r * s)  # This will multiply the decimal numbers
print(r / s)  # This will divide the decimal numbers
print(r - s)  # This will subtract the decimal numbers

print(r // s)  # This will perform floor division
print(r % s)   # This will give the remainder of the division   

# type conversion
t = 5
u = 2.5


print(t + u)  # This will add the integer and the float
print(float(t) + u)  # This will convert the integer to a float before adding
print(t + int(u))  # This will convert the float to an integer before adding    

# string formatting
name = "Alice"
age = 30    

print("My name is " + name + " and I am " + str(age) + " years old.")  # Using string concatenation
print("My name is {} and I am {} years old.".format(name, age))  # Using str.format() method
print(f"My name is {name} and I am {age} years old.")  # Using f-strings (available in Python 3.6 and later)