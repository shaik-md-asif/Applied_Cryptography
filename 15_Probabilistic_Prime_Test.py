# 15. Program to implement a basic probabilistic prime test

import random

def fermat_test(n, k=5):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    for _ in range(k):
        a = random.randint(2, n - 2)
        if pow(a, n - 1, n) != 1:
            return False  # n is definitely composite
    
    return True  # n is probably prime

def miller_rabin_test(n, k=5):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    
    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        
        if x == 1 or x == n - 1:
            continue
        
        composite = True
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                composite = False
                break
        
        if composite:
            return False
    
    return True

n = int(input("Enter a number: "))
fermat = fermat_test(n, k=10)
mr = miller_rabin_test(n, k=10)
print(f"Fermat: {fermat}")
print(f"Miller-Rabin: {mr}")


# OUTPUT:
# Enter a number: 17
# Fermat: True
# Miller-Rabin: True
