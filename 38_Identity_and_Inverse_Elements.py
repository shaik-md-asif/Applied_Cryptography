# 38. Program to find identity and inverse elements in a group

def find_identity(elements, n):
    for e in elements:
        is_identity = True
        for a in elements:
            if (a + e) % n != a or (e + a) % n != a:
                is_identity = False
                break
        if is_identity:
            return e
    return None

def find_inverse(a, identity, elements, n):
    for b in elements:
        if (a + b) % n == identity and (b + a) % n == identity:
            return b
    return None

a = int(input("Enter element: "))
n = int(input("Enter n: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

identity = find_identity(elements, n)
if identity is not None:
    inverse = find_inverse(a, identity, elements, n)
    print(f"Identity: {identity}")
    print(f"Inverse of {a}: {inverse}")
else:
    print("No identity element found")


# OUTPUT:
# Enter element: 2
# Enter n: 5
# Enter elements (space-separated): 0 1 2 3 4
# Identity: 0
# Inverse of 2: 3
