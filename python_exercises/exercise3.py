
# Exercise 3: Print Numbers
# Print all numbers from 1 to N.

n = int(input("Enter N: "))

if n < 1:
    print("Enter a positive integer.")
else:
    for i in range(1, n + 1):
        print(i)
