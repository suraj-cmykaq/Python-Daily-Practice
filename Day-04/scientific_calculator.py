import math

num = float(input("Enter a number: "))
power = float(input("Enter the power: "))

# Square root
if num >= 0:
    print("Square root:", math.sqrt(num))
else:
    print("Square root is not defined for negative numbers.")

# Factorial
if num >= 0 and num.is_integer():
    print("Factorial:", math.factorial(int(num)))
else:
    print("Factorial requires a non-negative integer.")

# Ceiling and floor
print("Ceiling:", math.ceil(num))
print("Floor:", math.floor(num))

# Power
print("Power:", math.pow(num, power))