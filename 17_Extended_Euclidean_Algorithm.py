# 17. Program to implement the Extended Euclidean Algorithm

def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x, y = extended_gcd(b, a % b)
        return gcd, y, x - (a // b) * y

a = int(input("Enter a: "))
b = int(input("Enter b: "))
gcd, x, y = extended_gcd(a, b)
print(f"GCD = {gcd}")
print(f"x = {x}, y = {y}")
print(f"{a}*{x} + {b}*{y} = {gcd}")


# OUTPUT:
# Enter a: 35
# Enter b: 15
# GCD = 5
# x = 1, y = -2
# 35*1 + 15*-2 = 5
