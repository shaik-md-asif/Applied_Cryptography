# 59. Program to implement mini RSA encryption and decryption

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def find_d(e, phi_n):
    gcd, x, _ = extended_gcd(e, phi_n)
    if gcd != 1:
        return None
    return x % phi_n

def mini_rsa_encrypt(m, e, n):
    return pow(m, e, n)

def mini_rsa_decrypt(c, d, n):
    return pow(c, d, n)

p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))
e = int(input("Enter public exponent e: "))
m = int(input("Enter message m: "))

n = p * q
phi_n = (p - 1) * (q - 1)
d = find_d(e, phi_n)

if d:
    c = mini_rsa_encrypt(m, e, n)
    decrypted = mini_rsa_decrypt(c, d, n)
    print(f"n = {n}, φ(n) = {phi_n}")
    print(f"Public key (e, n) = ({e}, {n})")
    print(f"Private key (d, n) = ({d}, {n})")
    print(f"Encrypted: {c}")
    print(f"Decrypted: {decrypted}")
else:
    print("Invalid parameters")


# OUTPUT:
# Enter prime p: 5
# Enter prime q: 7
# Enter public exponent e: 5
# Enter message m: 3
# n = 35, φ(n) = 24
# Public key (e, n) = (5, 35)
# Private key (d, n) = (5, 35)
# Encrypted: 33
# Decrypted: 3
