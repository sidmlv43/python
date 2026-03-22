# list comprehension is a concise way to create lists

evens = [x for x in range(10) if x % 2 == 0]
print(evens)  # This will print [0, 2, 4, 6, 8]


# dictionary comprehension is a concise way to create dictionaries

squares = {x: x**2 for x in range(10)}
print(squares)  # This will print {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

cubes = {x: x ** 3 for x in range(40)}
print(cubes)  # This will print {0: 0, 1: 1, 2: 8, 3: 27, 4: 64, 5: 125, 6: 216, 7: 343, 8: 512, 9: 729, ... , 39: 59319}