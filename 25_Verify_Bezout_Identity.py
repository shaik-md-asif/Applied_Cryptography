# 25. Program to verify Bézout's identity

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def verify_bezout_identity(a, b):
    gcd, x, y = extended_gcd(a, b)
    result = a * x + b * y
    return {
        'gcd': gcd,
        'x': x,
        'y': y,
        'verification': result == gcd
    }

a = int(input("Enter a: "))
b = int(input("Enter b: "))
result = verify_bezout_identity(a, b)
print(f"GCD = {result['gcd']}")
print(f"x = {result['x']}, y = {result['y']}")
print(f"Verification: {result['verification']}")


# OUTPUT:
# Enter a: 35
# Enter b: 15
# GCD = 5
# x = 1, y = -2
# Verification: True
