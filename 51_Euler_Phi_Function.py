# 51. Program to calculate Euler's totient function φ(n)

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

def euler_phi_naive(n):
    import math
    count = 0
    for i in range(1, n + 1):
        if math.gcd(i, n) == 1:
            count += 1
    return count

n = int(input("Enter n: "))
phi = euler_phi(n)
print(f"φ({n}) = {phi}")


# OUTPUT:
# Enter n: 10
# φ(10) = 4
