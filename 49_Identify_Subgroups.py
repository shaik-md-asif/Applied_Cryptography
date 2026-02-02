# 49. Program to identify subgroups of a given group

def is_subgroup(H, G, n):
    if not all(h in G for h in H):
        return False, "H not subset of G"
    
    for a in H:
        for b in H:
            if (a + b) % n not in H:
                return False, "Not closed"
    
    identity = None
    for e in H:
        is_identity = True
        for x in H:
            if (x + e) % n != x or (e + x) % n != x:
                is_identity = False
                break
        if is_identity:
            identity = e
            break
    
    if identity is None:
        return False, "No identity"
    
    for a in H:
        inverse_found = False
        for b in H:
            if (a + b) % n == identity and (b + a) % n == identity:
                inverse_found = True
                break
        if not inverse_found:
            return False, f"No inverse for {a}"
    
    return True, "Is a subgroup"

n = int(input("Enter n: "))
G = list(map(int, input("Enter group G (space-separated): ").split()))
H = list(map(int, input("Enter subgroup H (space-separated): ").split()))

is_sub, message = is_subgroup(H, G, n)
print(f"Subgroup: {is_sub}")
print(message)


# OUTPUT:
# Enter n: 5
# Enter group G (space-separated): 0 1 2 3 4
# Enter subgroup H (space-separated): 0 2 4
# Subgroup: False
# Not closed
