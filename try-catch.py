# try-except in python

# try-except is used to handle exceptions in python
# exceptions are errors that occur during the execution of a program
# if an exception occurs, the program will stop executing and display an error message
# try-except allows us to handle exceptions gracefully and continue executing the program


try:
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))
    result = x / y
    print("The result of", x, "/", y, "is:", result)
except ValueError:
    print("Invalid input. Please enter a valid number.")
except ZeroDivisionError:
    print("Cannot divide by zero. Please enter a non-zero number.")
except Exception as e:
    print("An error occurred:", e)  




# finally block is used to execute code that must be executed regardless of whether an exception occurred or not
# the code in the finally block will be executed after the try block and any except blocks,

try:
    x = int(input("Enter a number: "))
    y = int(input("Enter another number: "))
    result = x / y
    print("The result of", x, "/", y, "is:", result)
except ValueError:
    print("Invalid input. Please enter a valid number.")
except ZeroDivisionError:         
    print("Cannot divide by zero. Please enter a non-zero number.")
except Exception as e:
    print("An error occurred:", e)
finally:
    print("This will always be executed, regardless of whether an exception occurred or not.") 

