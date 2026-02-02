# 41. Program to check whether a ring is commutative

def verify_commutative_ring(elements, n):
    for a in elements:
        for b in elements:
            if (a * b) % n != (b * a) % n:
                return False
    return True

n = int(input("Enter n: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

commutative = verify_commutative_ring(elements, n)
print(f"Commutative ring: {commutative}")


# OUTPUT:
# Enter n: 5
# Enter elements (space-separated): 0 1 2 3 4
# Commutative ring: True
