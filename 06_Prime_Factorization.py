# 6. Program to perform prime factorization of a given integer

def prime_factorization(n):
    factors = []
    d = 2
    
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    
    if n > 1:
        factors.append(n)
    
    return factors

def prime_factorization_with_powers(n):
    factors = {}
    d = 2
    
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    
    return factors

n = int(input("Enter a number: "))
factors = prime_factorization(n)
factors_with_powers = prime_factorization_with_powers(n)
print(f"Factors: {factors}")
print(f"With powers: {factors_with_powers}")


# OUTPUT:
# Enter a number: 12
# Factors: [2, 2, 3]
# With powers: {2: 2, 3: 1}
