# 35. Program to demonstrate overflow-safe arithmetic using modulo operations

def safe_modular_operations(a, b, exp, m):
    sum_result = ((a % m) + (b % m)) % m
    
    prod_result = ((a % m) * (b % m)) % m
    
    pow_result = pow(a, exp, m)
    
    return sum_result, prod_result, pow_result

a = int(input("Enter a: "))
b = int(input("Enter b: "))
exp = int(input("Enter exponent: "))
m = int(input("Enter modulus: "))

sum_r, prod_r, pow_r = safe_modular_operations(a, b, exp, m)
print(f"Sum: {sum_r}")
print(f"Product: {prod_r}")
print(f"Power: {pow_r}")


# OUTPUT:
# Enter a: 100
# Enter b: 200
# Enter exponent: 5
# Enter modulus: 7
# Sum: 6
# Product: 1
# Power: 4
