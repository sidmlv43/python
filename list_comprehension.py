# list comprehension is a concise way to create lists

evens = [x for x in range(10) if x % 2 == 0]
print(evens)  # This will print [0, 2, 4, 6, 8]