# 36. Program to verify whether a given set forms a group under addition modulo n

def group_add_mod_n(a, b, n):
    return (a + b) % n

def is_group(operation, elements, n):
    for a in elements:
        for b in elements:
            if operation == 'add':
                result = (a + b) % n
            elif operation == 'mul':
                result = (a * b) % n
            if result not in elements:
                return False, "Closure fails"\n    return True, "Is a group"

a = int(input("Enter a: "))
b = int(input("Enter b: "))
n = int(input("Enter n: "))
result = group_add_mod_n(a, b, n)
print(f"({a} + {b}) mod {n} = {result}")


# OUTPUT:
# Enter a: 3
# Enter b: 5
# Enter n: 7
# (3 + 5) mod 7 = 1
