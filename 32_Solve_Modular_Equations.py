# 32. Program to solve simple modular equations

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

def solve_modular_equation(a, b, n):
    g = math.gcd(a, n)
    if b % g != 0:
        return []
    
    a_reduced = a // g
    b_reduced = b // g
    n_reduced = n // g
    
    inv = modular_inverse(a_reduced, n_reduced)
    if inv is None:
        return []
    x0 = (inv * b_reduced) % n_reduced
    
    solutions = []
    for i in range(g):
        solutions.append((x0 + i * n_reduced) % n)
    return sorted(solutions)

a = int(input("Enter a: "))
b = int(input("Enter b: "))
n = int(input("Enter n: "))
solutions = solve_modular_equation(a, b, n)
print(f"Solutions: {solutions}")


# OUTPUT:
# Enter a: 2
# Enter b: 4
# Enter n: 6
# Solutions: [2, 5]
