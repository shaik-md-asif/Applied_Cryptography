# 29. Program to compute large modulo m

def large_sum_mod(a, b, m):
    return ((a % m) + (b % m)) % m

def large_product_mod(a, b, m):
    return ((a % m) * (b % m)) % m

def large_power_mod(base, exp, m):
    return pow(base, exp, m)

a = int(input("Enter a: "))
b = int(input("Enter b: "))
exp = int(input("Enter exponent: "))
m = int(input("Enter modulus: "))

sum_result = large_sum_mod(a, b, m)
prod_result = large_product_mod(a, b, m)
pow_result = large_power_mod(a, exp, m)

print(f"({a} + {b}) mod {m} = {sum_result}")
print(f"({a} * {b}) mod {m} = {prod_result}")
print(f"{a}^{exp} mod {m} = {pow_result}")


# OUTPUT:
# Enter a: 100
# Enter b: 200
# Enter exponent: 5
# Enter modulus: 7
# (100 + 200) mod 7 = 6
# (100 * 200) mod 7 = 1
# 100^5 mod 7 = 4
