# 37. Program to verify whether a given group is Abelian or not Abelian

def verify_abelian_group(elements, n):
    for a in elements:
        for b in elements:
            if (a + b) % n != (b + a) % n:
                return False
    return True

def verify_associativity(elements, n):
    for a in elements:
        for b in elements:
            for c in elements:
                left = ((a + b) % n + c) % n
                right = (a + (b + c) % n) % n
                if left != right:
                    return False
    return True

n = int(input("Enter n: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

abelian = verify_abelian_group(elements, n)
associative = verify_associativity(elements, n)

print(f"Abelian: {abelian}")
print(f"Associative: {associative}")


# OUTPUT:
# Enter n: 5
# Enter elements (space-separated): 0 1 2 3 4
# Abelian: True
# Associative: True
