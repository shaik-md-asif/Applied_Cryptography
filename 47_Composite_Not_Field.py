# 47. Program to demonstrate why ℤₙ is not a field when n is composite

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def find_zero_divisors(n):
    zero_divisors = []
    for a in range(1, n):
        for b in range(1, n):
            if (a * b) % n == 0:
                if a not in zero_divisors:
                    zero_divisors.append(a)
                break
    return zero_divisors

def verify_field_property(n):
    if is_prime(n):
        return True, "Is a field (n is prime)"
    
    zero_divisors = find_zero_divisors(n)
    if zero_divisors:
        return False, f"Has zero divisors: {zero_divisors}"
    return False, "Not a field"

n = int(input("Enter composite n: "))

is_field, message = verify_field_property(n)
print(f"Z{n}: {message}")


# OUTPUT:
# Enter composite n: 6
# Z6: Has zero divisors: [2, 3, 4]
