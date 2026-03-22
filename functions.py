# functions in python

# defining a function
def greet(name):
    print("Hello, " + name + "!")


def aggregate(a, b):
    return a + b

def is_even(n):
    return not n % 2

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# args and kwargs

# *args allows us to pass a variable number of positional arguments to a function
# in simple words, it allows us to pass any number of arguments to a function without having to define them in advance

# the arguments passed to *args are stored in a tuple, which is an immutable data structure in Python. 
# This means that we cannot modify the contents of the tuple, but we can access its elements using indexing and slicing.
# *args is often used when we want to create a function that can accept a variable number of arguments, such as a function that calculates the sum of all the numbers passed to it.

def print_args(*args):
    print("Positional arguments:", args)


def add_all(*args):
    result = 0
    for num in args:
        result += num
    return result



# **kwargs allows us to pass a variable number of keyword arguments to a function
# in simple words, it allows us to pass any number of named arguments to a function without
# having to define them in advance
# the arguments passed to **kwargs are stored in a dictionary, which is a mutable data structure in Python.
# This means that we can modify the contents of the dictionary, and we can access its elements using keys.
# **kwargs is often used when we want to create a function that can accept a variable number of named arguments, 
# such as a function that prints the details of a person, where the details can be passed as keyword arguments.

def print_kwargs(**kwargs):
    print("Keyword arguments:", kwargs)


# args and kwargs can be used together in a function, but *args must come before **kwargs in the function definition.

def combined(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)


if __name__ == "__main__":
    greet("Siddharth")  # This will call the greet function and print "Hello, Sidharth!"
    print(factorial(5))  # This will call the factorial function and return 120
    print(aggregate(10, 20))  # This will call the aggregate function and return 30
    print(is_even(10))  # This will call the is_even function and return True
    print(is_even(11))  # This will call the is_even function 
    print_args(1, 2, 3, "hello", True)  # This will call the print_args function and print the arguments   
    print(add_all(1, 2, 3, 4, 5))  # This will call the add_all function and return 15 
    print_kwargs(name="Siddharth", age=25, city="New York")  # This will call the print_kwargs function and print the keyword arguments
