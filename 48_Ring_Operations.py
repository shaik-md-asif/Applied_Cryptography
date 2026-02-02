# 48. Program to implement ring operations programmatically

def ring_add(a, b, n):
    return (a + b) % n

def ring_mul(a, b, n):
    return (a * b) % n

def ring_power(a, exp, n):
    return pow(a, exp, n)

def distributive_property(a, b, c, n):
    left = ring_mul(a, ring_add(b, c, n), n)
    right = ring_add(ring_mul(a, b, n), ring_mul(a, c, n), n)
    return left == right

a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))
exp = int(input("Enter exponent: "))
n = int(input("Enter n: "))

add_result = ring_add(a, b, n)
mul_result = ring_mul(a, b, n)
pow_result = ring_power(a, exp, n)
distributive = distributive_property(a, b, c, n)

print(f"({a} + {b}) mod {n} = {add_result}")
print(f"({a} * {b}) mod {n} = {mul_result}")
print(f"{a}^{exp} mod {n} = {pow_result}")
print(f"Distributive: {distributive}")


# OUTPUT:
# Enter a: 3
# Enter b: 4
# Enter c: 5
# Enter exponent: 2
# Enter n: 7
# (3 + 4) mod 7 = 0
# (3 * 4) mod 7 = 5
# 3^2 mod 7 = 2
# Distributive: True
