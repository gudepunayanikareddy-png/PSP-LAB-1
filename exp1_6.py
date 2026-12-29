
# Q1: Basic Calculator
a = 10
b = 5
print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)

# Q2: Grade Classifier
marks = 85
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
elif marks >= 60:
    print("Grade D")
else:
    print("Fail")

# Q3: Even or Odd
n = 7
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q4: Multiplication Table
n = 5
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# Q5: Sum of N Natural Numbers
n = 5
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum =", total)
