# conditionals.py
# This program demonstrates the use of conditionals in Python.

# if statement
x = 10
if x > 5:
    print("x is greater than 5")
# if-else statement
y = 3
if y % 2 == 0:
    print("y is even")
else:     
    print("y is odd")


# if-elif-else statement

z = 15
if z < 10:
    print("z is less than 10")
elif z < 20:
    print("z is between 10 and 20")
else:
    print("z is greater than or equal to 20")



# flow-control with conditionals

# find all even numbers between 1 and 20

print("Even numbers between 1 and 20:")
for i in range(1, 21):
    if not i % 2:  # This checks if i is even
        print(i)


print("Even numbers between 1 and 20:")
# find all odd numbers between 1 and 20

for i in range(1, 21):
    if i % 2:
        print(i)



print("Numbers between 1 and 20 that are divisible by 3:")
# find all numbers between 1 and 20 that are divisible by 3

for i in range(1, 21):
    if not i % 3:
        print(i)


# find all numbers between 1 and 20 that are divisible by both 2 and 3
print("Numbers between 1 and 20 that are divisible by both 2 and 3:")
for i in range(1, 21):
    if not i % 2 and not i % 3:
        print(i)