# 16. Program to compute GCD using the Euclidean Algorithm

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def gcd_recursive(a, b):
    if b == 0:
        return a
    return gcd_recursive(b, a % b)

a = int(input("Enter a: "))
b = int(input("Enter b: "))
result = gcd(a, b)
result_rec = gcd_recursive(a, b)
print(f"GCD({a}, {b}) = {result}")
print(f"GCD (recursive) = {result_rec}")


# OUTPUT:
# Enter a: 48
# Enter b: 18
# GCD(48, 18) = 6
# GCD (recursive) = 6
