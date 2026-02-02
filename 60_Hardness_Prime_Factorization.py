# 60. Program to demonstrate hardness of integer factorization problem

import time

def trial_division(n):
    factors = []
    d = 2
    
    start = time.time()
    
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    
    if n > 1:
        factors.append(n)
    
    elapsed = time.time() - start
    
    return factors, elapsed

def analyze_factorization_hardness(n):
    factors, elapsed = trial_division(n)
    
    if len(factors) == 2 and factors[0] * factors[1] == n:
        p, q = factors[0], factors[1]
        return p, q, elapsed
    else:
        return None, None, elapsed

p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))

n = p * q
p_found, q_found, time_taken = analyze_factorization_hardness(n)

if p_found and q_found:
    print(f"n = {n}")
    print(f"Factors: {p_found} * {q_found}")
    print(f"Time taken: {time_taken:.6f} seconds")
else:
    print("Factorization failed")


# OUTPUT:
# Enter prime p: 7
# Enter prime q: 11
# n = 77
# Factors: 7 * 11
# Time taken: 0.000002 seconds
