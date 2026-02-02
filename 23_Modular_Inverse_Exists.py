# 23. Program to check whether a modular inverse exists

import math

def modular_inverse_exists(a, m):
    return math.gcd(a, m) == 1

def modular_inverse(a, m):
    if not modular_inverse_exists(a, m):
        return None
    
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

a = int(input("Enter a: "))
m = int(input("Enter m: "))
exists = modular_inverse_exists(a, m)
print(f"Inverse exists: {exists}")
if exists:
    inv = modular_inverse(a, m)
    print(f"Inverse = {inv}")


# OUTPUT:
# Enter a: 3
# Enter m: 7
# Inverse exists: True
# Inverse = 5
