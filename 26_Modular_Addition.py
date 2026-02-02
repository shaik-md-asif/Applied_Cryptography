# 26. Program to perform modular addition

def modular_add(a, b, m):
    return (a + b) % m

def modular_add_safe(a, b, m):
    return ((a % m) + (b % m)) % m

a = int(input("Enter a: "))
b = int(input("Enter b: "))
m = int(input("Enter m: "))
result = modular_add(a, b, m)
print(f"({a} + {b}) mod {m} = {result}")


# OUTPUT:
# Enter a: 5
# Enter b: 7
# Enter m: 10
# (5 + 7) mod 10 = 2
