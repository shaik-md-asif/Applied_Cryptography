# 58. Program to compute φ(n) = (p-1)(q-1) for RSA key generation

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def euler_phi_for_prime_product(p, q):
    if not is_prime(p) or not is_prime(q):
        return None
    
    return (p - 1) * (q - 1)

def rsa_key_generation(p, q):
    if not is_prime(p) or not is_prime(q):
        return None
    
    n = p * q
    phi_n = euler_phi_for_prime_product(p, q)
    
    return n, phi_n

p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))

n, phi_n = rsa_key_generation(p, q)
if n:
    print(f"n = p * q = {p} * {q} = {n}")
    print(f"φ(n) = (p-1)(q-1) = {p-1} * {q-1} = {phi_n}")
else:
    print("Invalid input")


# OUTPUT:
# Enter prime p: 7
# Enter prime q: 11
# n = p * q = 7 * 11 = 77
# φ(n) = (p-1)(q-1) = 6 * 10 = 60
