# 18. Program to find Bézout coefficients using Extended Euclid

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def bezout_coefficients(a, b):
    return extended_gcd(a, b)

a = int(input("Enter a: "))
b = int(input("Enter b: "))
gcd, x, y = bezout_coefficients(a, b)
print(f"GCD = {gcd}")
print(f"Bézout coefficients: x = {x}, y = {y}")


# OUTPUT:
# Enter a: 35
# Enter b: 15
# GCD = 5
# Bézout coefficients: x = 1, y = -2
