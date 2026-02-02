# 27. Program to perform modular multiplication

def modular_mul(a, b, m):
    return (a * b) % m

def modular_mul_safe(a, b, m):
    return ((a % m) * (b % m)) % m

a = int(input("Enter a: "))
b = int(input("Enter b: "))
m = int(input("Enter m: "))
result = modular_mul(a, b, m)
print(f"({a} * {b}) mod {m} = {result}")


# OUTPUT:
# Enter a: 6
# Enter b: 7
# Enter m: 10
# (6 * 7) mod 10 = 2
