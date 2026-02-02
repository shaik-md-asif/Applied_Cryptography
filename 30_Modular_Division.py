# 30. Program to perform modular division using modular inverse

import math

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def modular_inverse(a, m):
    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        return None
    return x % m

def modular_division(a, b, m):
    inv = modular_inverse(b, m)
    if inv is None:
        return None
    return (a * inv) % m

a = int(input("Enter a: "))
b = int(input("Enter b: "))
m = int(input("Enter m: "))
result = modular_division(a, b, m)
if result is not None:
    print(f"({a} / {b}) mod {m} = {result}")
else:
    print("Division not possible")


# OUTPUT:
# Enter a: 6
# Enter b: 3
# Enter m: 7
# (6 / 3) mod 7 = 2
