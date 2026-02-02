# 53. Program to verify Euler's theorem for given values

import math

def euler_phi(n):
    result = n
    p = 2
    
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    
    if n > 1:
        result -= result // n
    
    return result

def verify_eulers_theorem(a, n):
    if math.gcd(a, n) != 1:
        return False, "gcd(a, n) must be 1"
    
    phi_n = euler_phi(n)
    result = pow(a, phi_n, n)
    
    return result == 1, f"a^φ(n) = {result} (mod {n})"

a = int(input("Enter a: "))
n = int(input("Enter n: "))

valid, message = verify_eulers_theorem(a, n)
print(f"Euler's theorem verified: {valid}")
print(message)


# OUTPUT:
# Enter a: 3
# Enter n: 10
# Euler's theorem verified: True
# a^φ(n) = 1 (mod 10)
