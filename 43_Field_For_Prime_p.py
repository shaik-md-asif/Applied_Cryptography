# 43. Program to verify that ℤₚ forms a field for prime p

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def verify_zp_field(p):
    if not is_prime(p):
        return False, f"{p} is not prime"
    
    return True, f"Z{p} is a field"

def multiplicative_group_zp(p):
    return list(range(1, p))

p = int(input("Enter prime p: "))

is_field, message = verify_zp_field(p)
if is_field:
    mult_group = multiplicative_group_zp(p)
    print(f"Z{p} is a field")
    print(f"Multiplicative group: {mult_group}")
else:
    print(message)


# OUTPUT:
# Enter prime p: 7
# Z7 is a field
# Multiplicative group: [1, 2, 3, 4, 5, 6]
