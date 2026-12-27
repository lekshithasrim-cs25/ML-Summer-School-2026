# Exercise 1: Even or Odd
num = 10
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Exercise 2: Largest of Two Numbers
a = 10
b = 25
if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)


# Exercise 3: Sum of Numbers
n = 5
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)


# Exercise 4: Multiplication Table
num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Exercise 5: Factorial
num = 5
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial:", fact)

OUTPUT:
Even number
Largest: 25
Sum: 15
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50
Factorial: 120
