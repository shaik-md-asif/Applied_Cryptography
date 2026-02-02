# 57. Program to compute modular inverse using Euler's theorem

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

def modular_inverse_euler(a, n):
    if math.gcd(a, n) != 1:
        return None
    
    phi_n = euler_phi(n)
    inv = pow(a, phi_n - 1, n)
    
    return inv

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def modular_inverse_extended_gcd(a, n):
    gcd, x, _ = extended_gcd(a, n)
    if gcd != 1:
        return None
    return x % n

a = int(input("Enter a: "))
n = int(input("Enter n: "))

inv_euler = modular_inverse_euler(a, n)
inv_egcd = modular_inverse_extended_gcd(a, n)

if inv_euler:
    print(f"Inverse (Euler): {inv_euler}")
    print(f"Inverse (Extended GCD): {inv_egcd}")
    print(f"Verification: {a} * {inv_euler} mod {n} = {(a * inv_euler) % n}")
else:
    print("Inverse does not exist")


# OUTPUT:
# Enter a: 3
# Enter n: 7
# Inverse (Euler): 5
# Inverse (Extended GCD): 5
# Verification: 3 * 5 mod 7 = 1
