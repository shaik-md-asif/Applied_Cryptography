# 28. Program to perform modular exponentiation using fast exponentiation

def modular_exponentiation_naive(base, exp, mod):
    result = 1
    for _ in range(exp):
        result = (result * base) % mod
    return result

def modular_exponentiation_fast(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp >> 1
        base = (base * base) % mod
    return result

base = int(input("Enter base: "))
exp = int(input("Enter exponent: "))
mod = int(input("Enter modulus: "))
result = modular_exponentiation_fast(base, exp, mod)
print(f"{base}^{exp} mod {mod} = {result}")


# OUTPUT:
# Enter base: 2
# Enter exponent: 10
# Enter modulus: 5
# 2^10 mod 5 = 4
