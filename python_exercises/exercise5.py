
# Exercise 5: Count Digits
# Count the number of digits in an integer.

number = abs(int(input("Enter a number: ")))

count = 0

while number > 0:
    number //= 10
    count += 1

if count == 0:
    count = 1

print("Number of digits:", count)
