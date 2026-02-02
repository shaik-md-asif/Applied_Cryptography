# 52. Program to calculate Euler's totient function using prime factorization

def prime_factorization(n):
    factors = []
    d = 2
    
    while d * d <= n:
        count = 0
        while n % d == 0:
            count += 1
            n //= d
        if count > 0:
            factors.append((d, count))
        d += 1
    
    if n > 1:
        factors.append((n, 1))
    
    return factors

def euler_phi_from_factorization(n):
    factors = prime_factorization(n)
    phi = 1
    
    for p, k in factors:
        phi *= (p - 1) * (p ** (k - 1))
    
    return phi

n = int(input("Enter n: "))
factors = prime_factorization(n)
phi = euler_phi_from_factorization(n)
print(f"Prime factorization: {factors}")
print(f"φ({n}) = {phi}")


# OUTPUT:
# Enter n: 12
# Prime factorization: [(2, 2), (3, 1)]
# φ(12) = 4
