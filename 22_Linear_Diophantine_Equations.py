# 22. Program to solve linear Diophantine equations

import math

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def solve_diophantine(a, b, c):
    gcd, x0, y0 = extended_gcd(a, b)
    
    if c % gcd != 0:
        return None
    
    x0 *= c // gcd
    y0 *= c // gcd
    
    return x0, y0

a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))
result = solve_diophantine(a, b, c)
if result:
    x, y = result
    print(f"x = {x}, y = {y}")
    print(f"{a}*{x} + {b}*{y} = {c}")
else:
    print("No solution")


# OUTPUT:
# Enter a: 3
# Enter b: 5
# Enter c: 1
# x = 2, y = -1
# 3*2 + 5*-1 = 1
