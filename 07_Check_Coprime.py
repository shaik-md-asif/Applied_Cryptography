# 7. Program to check whether two numbers are co-prime

import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def are_coprime(a, b):
    return gcd(a, b) == 1

a = int(input("Enter a: "))
b = int(input("Enter b: "))
result = are_coprime(a, b)
gcd_val = gcd(a, b)
print(f"GCD = {gcd_val}")
print(f"Coprime: {result}")


# OUTPUT:
# Enter a: 7
# Enter b: 10
# GCD = 1
# Coprime: True
