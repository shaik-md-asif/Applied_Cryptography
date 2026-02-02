# 39. Program to verify whether a given structure forms a ring

def verify_ring(elements, n):
    for a in elements:
        for b in elements:
            if (a + b) % n not in elements:
                return False, "Not closed under addition"
    
    for a in elements:
        for b in elements:
            if (a * b) % n not in elements:
                return False, "Not closed under multiplication"
    
    return True, "Forms a ring"

n = int(input("Enter n: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

is_ring, message = verify_ring(elements, n)
print(f"Ring: {is_ring}")
print(message)


# OUTPUT:
# Enter n: 5
# Enter elements (space-separated): 0 1 2 3 4
# Ring: True
# Forms a ring
