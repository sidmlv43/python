# loops in python

# for loop
for i in range(5):
    print(i)


# while loop
j = 0
while j < 5:
    print(j)
    j += 1


# There is no ++ operator in Python, we use += 1 instead
# there is no do-while loop in Python, we can use a while loop to achieve the same result
k = 0

while True:
    print(k)
    k += 1
    if k >= 5:
        break  # This will exit the loop when k is greater than or equal to 5

    