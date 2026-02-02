# 54. Program to verify Fermat's Little Theorem for given values

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def verify_fermats_little_theorem(a, p):
    if not is_prime(p):
        return False, f"{p} is not prime"
    
    if a % p == 0:
        return False, f"gcd({a}, {p}) != 1"
    
    result = pow(a, p - 1, p)
    return result == 1, f"a^(p-1) = {result} (mod {p})"

a = int(input("Enter a: "))
p = int(input("Enter prime p: "))

valid, message = verify_fermats_little_theorem(a, p)
print(f"Fermat's Little Theorem verified: {valid}")
print(message)


# OUTPUT:
# Enter a: 3
# Enter prime p: 7
# Fermat's Little Theorem verified: True
# a^(p-1) = 1 (mod 7)
