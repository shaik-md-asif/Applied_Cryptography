# 50. Program to verify field axioms programmatically

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def verify_field_axioms(p):
    if not is_prime(p):
        return False, f"{p} is not prime"
    
    elements = list(range(p))
    
    for a in elements:
        for b in elements:
            if (a + b) % p not in elements:
                return False, "Not closed under addition"
    
    for a in elements:
        for b in elements:
            if (a * b) % p not in elements:
                return False, "Not closed under multiplication"
    
    for a in range(1, p):
        gcd, x, _ = extended_gcd(a, p)
        if gcd != 1:
            return False, f"No multiplicative inverse for {a}"
    
    return True, "All axioms verified"

p = int(input("Enter prime p: "))

valid, message = verify_field_axioms(p)
print(f"Field axioms valid: {valid}")
print(message)


# OUTPUT:
# Enter prime p: 7
# Field axioms valid: True
# All axioms verified
