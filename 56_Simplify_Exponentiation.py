# 56. Program to simplify large exponents using Euler's theorem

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

def simplify_exponent(a, exp, n):
    phi_n = euler_phi(n)
    reduced_exp = exp % phi_n
    
    direct = pow(a, exp, n)
    simplified = pow(a, reduced_exp, n)
    
    return direct, simplified, reduced_exp

a = int(input("Enter base a: "))
exp = int(input("Enter exponent: "))
n = int(input("Enter modulus n: "))

direct, simplified, reduced_exp = simplify_exponent(a, exp, n)
print(f"{a}^{exp} mod {n} = {direct}")
print(f"Reduced exponent: {exp} mod φ({n}) = {reduced_exp}")
print(f"Simplified result: {simplified}")


# OUTPUT:
# Enter base a: 3
# Enter exponent: 100
# Enter modulus n: 10
# 3^100 mod 10 = 1
# Reduced exponent: 100 mod φ(10) = 0
# Simplified result: 1
