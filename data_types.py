# data types

list_of_ints = [1, 2, 3, 4, 5]
list_of_floats = [1.1, 2.2, 3.3, 4.4, 5.5]
list_of_strings = ["one", "two", "three", "four", "five"]
list_of_booleans = [True, False, True, False, True]

mixed_list = [1, 2.2, "three", True]

# printing the lists
print(list_of_ints)
print(list_of_floats)          
print(list_of_strings)
print(list_of_booleans)
print(mixed_list)


# tuples
tuple_of_ints = (1, 2, 3, 4, 5)
tuple_of_floats = (1.1, 2.2, 3.3, 4.4, 5.5)
tuple_of_strings = ("one", "two", "three", "four", "five")
tuple_of_booleans = (True, False, True, False, True)

mixed_tuple = (1, 2.2, "three", True)

print(tuple_of_ints)
print(tuple_of_floats)
print(tuple_of_strings)
print(tuple_of_booleans)
print(mixed_tuple)


# tuple is immutable, we cannot change its elements
# tuple_of_ints[0] = 10  # This will cause an error

# tuple_of_ints[0]  = 44
# print(tuple_of_ints)  # This will print (44, 2, 3, 4, 5)

# how to create a tuple with a single element
single_element_tuple = (1,)  # We need to add a comma after the element
print(single_element_tuple)  # This will print (1,)


# sets
set_of_ints = {1, 2, 3, 4, 4, 5}
set_of_floats = {1.1, 2.2, 3.3, 4.4, 5.5}
set_of_strings = {"one", "two", "three", "four", "five"}

print(set_of_ints)
print(set_of_floats)
print(set_of_strings)

# sets are unordered, we cannot access their elements by index
# print(set_of_ints[0])  # This will cause an error

# print(set_of_strings)

# how to print set one by one
for element in set_of_strings:
    print(element)


# dictionaries
dict_of_ints = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
dict_of_floats = {"one": 1.1, "two": 2.2, "three": 3.3, "four": 4.4, "five": 5.5}
dict_of_strings = {"one": "one", "two": "two", "three": "three", "four": "four", "five": "five"}

print(dict_of_ints)
print(dict_of_floats)
print(dict_of_strings)


# dictionaries are unordered, we cannot access their elements by index
# dictionaries are used to store key-value pairs, we can access the values using the keys
print(dict_of_ints["one"])  # This will print 1


# methods to get all keys and values from a dictionary
print(dict_of_ints.keys())  # This will print dict_keys(['one', 'two', 'three', 'four', 'five'])
print(dict_of_ints.values())  # This will print dict_values([1, 2, 3, 4, 5])

# we can convert the keys and values to lists
print(list(dict_of_ints.keys()))  # This will print ['one', 'two', 'three', 'four', 'five']
print(list(dict_of_ints.values()))  # This


# methods available for lists, tuples, sets and dictionaries

# lists
my_list = [1, 2, 3, 4, 5]
print(my_list.append(6))  # This will add 6 to the end of the list
print(my_list)  # This will print [1, 2, 3,

my_list.insert(0, 0)  # This will insert 0 at index 0

print(my_list)  # This will print [0, 1, 2, 3, 4, 5, 6] 

my_list.remove(3)  # This will remove the first occurrence of 3 from the list
print(my_list)  # This will print [0, 1, 2, 4, 5, 6]

my_list.pop()  # This will remove the last element from the list
print(my_list)  # This will print [0, 1, 2, 4, 5]

# pop method can also take an index as an argument, if we want to remove an element at a specific index
my_list.pop(0)  # This will remove the element at index 0
print(my_list)  # This will print [1, 2, 4, 5]


# pop method returns the removed element, we can store it in a variable
removed_element = my_list.pop(1)  # This will remove the element at index 1 and store it in the variable removed_element
print(removed_element)  # This will print 2
print(my_list)  # This will print [1, 4, 5]


# tuples
my_tuple = (1, 2, 3, 4, 5)
# tuples are immutable, we cannot change their elements
# my_tuple.append(6)  # This will cause an error
# my_tuple.insert(0, 0)  # This will cause an error
# my_tuple.remove(3)  # This will cause an error
# my_tuple.pop()  # This will cause an error

my_tuple.count(3)  # This will return the number of occurrences of 3 in the tuple, which is 1
print(my_tuple.count(3))  # This will print 1
my_tuple.index(3)  # This will return the index of the first occurrence of 3 in the tuple, which is 2
print(my_tuple.index(3))  # This will print 2
print(my_tuple)  # This will print (1, 2, 3, 4, 5)


# sets
my_set = {1, 2, 3, 4, 5}
my_set.add(6)  # This will add 6 to the set
print(my_set)  # This will print {1, 2, 3, 4, 5, 6}
my_set.remove(3)  # This will remove 3 from the set
# my_set.remove(3)  # This will remove 3 from the set again, but it will cause an error because 3 is not in the set anymore
print(my_set)  # This will print {1, 2, 4, 5, 6}
my_set.discard(7)  # This will not cause an
# error even if 7 is not in the set
print(my_set)  # This will print {1, 2, 4, 5, 6}
my_set.pop()  # This will remove and return an arbitrary element from the set
print(my_set)  # This will print the set with one less element  

# dictionaries
my_dict = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
my_dict["six"] = 6  # This will add a new key-value pair to the dictionary
print(my_dict)  # This will print {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
my_dict["one"] = 10  # This will update the value of the key "one" to 10
print(my_dict)  # This will print {'one': 10, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
del my_dict["two"]  # This will remove the key-value pair with the key "two" from the dictionary
print(my_dict)  # This will print {'one': 10, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
removed = my_dict.pop("three")  # This will remove the key-value pair with the key "three" from the dictionary and return its value
print(removed)  # This will print 3
print(my_dict)  # This will print {'one': 10, 'four': 4, 'five': 5, 'six': 6}   

# methods to get all keys and values from a dictionary
print(my_dict.keys())  # This will print dict_keys(['one', 'four', 'five', 'six'])
print(my_dict.values())  # This will print dict_values([10, 4, 5, 6])
print(list(my_dict.keys()))  # This will print ['one', 'four', 'five', 'six']

# this will print [10, 4, 5, 6]
print(list(my_dict.values()))

# in dictionaries, we can also use the get method to access the values using the keys
print(my_dict.get("one"))  # This will print 10
print(my_dict.get("two"))  # This will print None because "two" is not in the dictionary anymore
print(my_dict.get("two", "Key not found"))  # This will print "Key not found" because "two" is not in the dictionary anymore and we provided

# in dictionaries, we can also use the setdefault method to get the value of a key, and if the key is not in the dictionary, it will add the key with a default value
print(my_dict.setdefault("two", 20))  # This will add the key "two" with the value 20 to the dictionary and return 20
print(my_dict)  # This will print {'one': 10, 'four': 4, 'five': 5, 'six': 6, 'two': 20}    

# we can also use the update method to update the dictionary with another dictionary
my_dict.update({"seven": 7, "eight": 8})  # This will add the key-value pairs from the given dictionary to my_dict
print(my_dict)  # This will print {'one': 10, 'four': 4, 'five': 5, 'six': 6, 'two': 20, 'seven': 7, 'eight': 8}



# list slicing
my_list = [1, 2, 3, 4, 5]
print(my_list[0:3])  # This will print [1, 2,   3]
print(my_list[2:])  # This will print [3, 4, 5]
print(my_list[:3])  # This will print [1, 2, 3]
print(my_list[:])  # This will print [1, 2, 3, 4, 5]

# reversing a list using slicing
print(my_list[::-1])  # This will print [5, 4, 3, 2, 1]

# [::] what each part means
# [start:stop:step]
# start is the index from where the slicing starts, default is 0
# stop is the index where the slicing ends, default is the length of the list
# step is the number of indices to skip, default is 1

print (my_list[0::2]) # This will print [1, 3, 5] because it starts from index 0 and skips every 2 indices
print(my_list[-1::-2]) # This will print [5, 3, 1] because it starts from the last index and skips every 2 indices in reverse order


# string slicing
my_string = "Hello, World!"
print(my_string[0:5])  # This will print "Hello"
print(my_string[7:])  # This will print "World!"
print(my_string[:5])  # This will print "Hello"
print(my_string[:])  # This will print "Hello, World!"
print(my_string[::-1])  # This will print "!dlroW ,olleH"

# works same as list slicing
print(my_string[0::2])  # This will print "Hlo ol!" because



# we can also use slicing to reverse a string
print(my_string[-1::-2])  # This will print "!lo olH" because


#strings are immutable, we cannot change their characters
# my_string[0] = "h"  # This will cause an error

# How string are stored in memory
# In Python, strings are immutable, which means that once a string is created, it cannot be changed.
#  When we create a string, Python allocates a block of memory to store the characters
# and the string is stored in that memory block. When we try to change a character in the string, 
# Python creates a new string with the updated character and allocates a new block of memory for it. 
# 
# The original string remains unchanged in its original memory location. 
# This is why strings are immutable in Python.

# Python handles string creation similar to Java?
# in Java, we have a string pool where string literals are stored, and 
# if we create a string using a string literal, it will be stored in the string pool. 
# If we create a string using the new keyword, it will be stored in the heap memory. 
# In Python, there is no concept of a string pool, and all strings are stored in the heap memory. 
# However, Python does have an optimization called "string interning" 
# where it may reuse immutable string objects to save memory, 
# but this is an implementation detail and not something that developers need to worry about.


# string methods

my_super_string = "  Hello, World!  "

print(my_super_string.strip())  # This will remove the leading and trailing whitespace and print "Hello, World!"
print(my_super_string.lower())  # This will convert the string to lowercase and print "  hello, world!  "
print(my_super_string.upper())  # This will convert the string to uppercase and print "  HELLO, WORLD!  "
print(my_super_string.replace("Hello", "Hi"))  # This will replace "Hello" with "Hi" and print "  Hi, World!  "
print(my_super_string.split(","))  # This will split the string into a list of substrings using "," as the delimiter and print ['  Hello', ' World!  ']
print(my_super_string.startswith("  Hello"))  # This will check if the string starts with "  Hello" and print True
print(my_super_string.endswith("!  "))  # This will check if the string ends with "!  " and print True  

# we can also use the in operator to check if a substring is present in the string
print("World" in my_super_string)  # This will check if "World" is present in my_super_string and print True
print("world" in my_super_string)  # This will check if "world" is present in my_super_string and print False because of case sensitivity   


# equality of lists, tuples, sets and dictionaries

list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(list1 == list2)  # This will print True because the contents of the lists are the same
print(list1 is list2)  # This will print False because list1 and list2 are different objects in memory


# difference between == and is
# == checks for value equality, it checks if the contents of the objects are the same
# is checks for identity, it checks if the objects are the same in memory

# None is a special constant in Python that represents the absence of a value or a null value.
# It is often used to indicate that a variable has no value or that a function does not
# return anything. None is a singleton, which means that there is only one instance of None in the entire Python runtime.
# We can check if a variable is None using the is operator, because None is a singleton
x = None
print(x is None)  # This will print True because x is None
print(x == None)  # This will also print True, but it is recommended to use
# the is operator to check for None because it is more explicit and faster than using ==


# we can also use the bool() function to check the truthiness of a value
print(bool(0))  # This will print False because 0 is considered false in Python
print(bool(1))  # This will print True because 1 is considered true in Python
print(bool(""))  # This will print False because an empty string is considered false in Python
print(bool("Hello"))  # This will print True because a non-empty string is considered true in Python
print(bool([]))  # This will print False because an empty list is considered false in Python
print(bool([1, 2, 3]))  # This will print True because a non-empty list is considered true in Python
print(bool(()))  # This will print False because an empty tuple is considered false in Python
print(bool((1, 2, 3)))  # This will print True because a non-empty tuple is considered true in Python

# in Python, the following values are considered false:
# None
# False
# 0 (zero of any numeric type)
# 0.0 (zero of any floating point type)
# 0j (zero of any complex type)
# empty sequences and collections: '', (), [], {}, set(), range(0)


# in Python, the following values are considered true:
# True  
# any non-zero number
# any non-empty sequence or collection: ' ', (0,), [0], {0: 0}, set([0]), range(1)



