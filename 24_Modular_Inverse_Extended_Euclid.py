# 24. Program to compute the modular inverse using the Extended Euclidean Algorithm

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

def modular_inverse(a, m):
    gcd, x, _ = extended_gcd(a, m)
    if gcd != 1:
        return None
    return x % m

a = int(input("Enter a: "))
m = int(input("Enter m: "))
inv = modular_inverse(a, m)
if inv:
    print(f"Inverse = {inv}")
    print(f"Verification: {a}*{inv} mod {m} = {(a*inv)%m}")
else:
    print("Inverse does not exist")


# OUTPUT:
# Enter a: 3
# Enter m: 7
# Inverse = 5
# Verification: 3*5 mod 7 = 1
