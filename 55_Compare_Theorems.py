# 55. Program to compare Euler's theorem and Fermat's Little Theorem

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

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

def compare_theorems(a, n):
    gcd_val = math.gcd(a, n)
    
    if gcd_val != 1:
        return None, "gcd(a, n) must be 1"
    
    phi_n = euler_phi(n)
    euler_result = pow(a, phi_n, n)
    
    if is_prime(n):
        fermat_result = pow(a, n - 1, n)
        return True, f"Euler: a^φ(n) = {euler_result}, Fermat: a^(n-1) = {fermat_result}"
    else:
        return True, f"Euler: a^φ(n) = {euler_result} (Fermat only for primes)"

a = int(input("Enter a: "))
n = int(input("Enter n: "))

valid, message = compare_theorems(a, n)
if valid:
    print(message)
else:
    print(message)


# OUTPUT:
# Enter a: 3
# Enter n: 7
# Euler: a^φ(n) = 1, Fermat: a^(n-1) = 1
