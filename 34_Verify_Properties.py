# 34. Program to verify properties of modular arithmetic

def verify_closure(op, elements, m):
    for a in elements:
        for b in elements:
            if op == 'add':
                result = (a + b) % m
            elif op == 'mul':
                result = (a * b) % m
            if result not in elements:
                return False
    return True

def verify_associativity(op, elements, m):
    for a in elements:
        for b in elements:
            for c in elements:
                if op == 'add':
                    left = ((a + b) % m + c) % m
                    right = (a + (b + c) % m) % m
                elif op == 'mul':
                    left = ((a * b) % m * c) % m
                    right = (a * (b * c) % m) % m
                if left != right:
                    return False
    return True

def verify_commutativity(op, elements, m):
    for a in elements:
        for b in elements:
            if op == 'add':
                left = (a + b) % m
                right = (b + a) % m
            elif op == 'mul':
                left = (a * b) % m
                right = (b * a) % m
            if left != right:
                return False
    return True

m = int(input("Enter m: "))
elements = list(map(int, input("Enter elements (space-separated): ").split()))

closure_add = verify_closure('add', elements, m)
assoc_add = verify_associativity('add', elements, m)
commut_add = verify_commutativity('add', elements, m)

print(f"Closure (add): {closure_add}")
print(f"Associativity (add): {assoc_add}")
print(f"Commutativity (add): {commut_add}")


# OUTPUT:
# Enter m: 7
# Enter elements (space-separated): 0 1 2 3 4 5 6
# Closure (add): True
# Associativity (add): True
# Commutativity (add): True
