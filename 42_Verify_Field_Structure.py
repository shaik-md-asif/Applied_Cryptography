# 42. Program to verify whether a given structure forms a field

import math

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def verify_field(p):
    if p < 2:
        return False, "p must be >= 2"
    
    for i in range(2, int(p**0.5) + 1):
        if p % i == 0:
            return False, f"p is not prime"
    
    elements = list(range(1, p))
    for a in elements:
        gcd, x, _ = extended_gcd(a, p)
        if gcd != 1:
            return False, f"No inverse for {a}"
    
    return True, "Forms a field"

p = int(input("Enter p: "))

is_field, message = verify_field(p)
print(f"Field: {is_field}")
print(message)


# OUTPUT:
# Enter p: 7
# Field: True
# Forms a field
