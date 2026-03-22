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



if __name__ == "__main__":
    greet("Siddharth")  # This will call the greet function and print "Hello, Sidharth!"
    print(factorial(5))  # This will call the factorial function and return 120
    print(aggregate(10, 20))  # This will call the aggregate function and return 30
    print(is_even(10))  # This will call the is_even function and return True
    print(is_even(11))  # This will call the is_even function 